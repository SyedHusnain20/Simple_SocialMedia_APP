from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, File, UploadFile, Depends, Form
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas import PostCreate, PostResponse, UserRead, UserCreate, UserUpdate
from app.db import Posts, User, create_db_and_tables, get_async_session, engine
from app.images import imagekit
import shutil
import os
import uuid
import tempfile
from app.users import current_active_user, fastapi_users, auth_backend



@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)


app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_register_router(UserRead,  UserCreate),
    prefix="/auth",
    tags=["auth"]
)

app.include_router(
    fastapi_users.get_reset_password_router(),
    prefix="/auth",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_verify_router(UserRead),
    prefix="/auth",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"],
    )


@app.post("/upload")
async def upload_post(
    file: UploadFile = File(...),
    user: User = Depends(current_active_user),
    caption: str = Form(""),
    session: AsyncSession = Depends(get_async_session)
):
    temp_file_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            temp_file_path = temp_file.name
            shutil.copyfileobj(file.file, temp_file)
        with open(temp_file_path, "rb") as upload_file:
            upload_result = imagekit.files.upload(
                file=upload_file,
                file_name=file.filename,
                use_unique_file_name=True,
                tags=["post_upload"]
            )
        if upload_result.url:
            url = upload_result.url
            file_name_uploaded = upload_result.name
        else:
            raise HTTPException(status_code=500, detail="ImageKit upload failed")

        post = Posts(caption=caption, 
                    user_id=user.id,
                    url=url, 
                    file_type= "Video" if file.content_type.startswith("video/") else "Image", 
                    file_name= file_name_uploaded
                    )

        session.add(post)
        await session.commit()
        await session.refresh(post)
        return post

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if temp_file_path and os.path.exists(temp_file_path):
            os.unlink(temp_file_path)
        file.file.close()



@app.get("/feed")
async def get_feed(
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
    ):
    result = await session.execute(select(Posts).order_by(Posts.created_at.desc()))
    posts = [row[0] for row in result.all()]

    result = await session.execute(select(User))
    users = [row[0] for row in result.all()]
    user_dict = {u.id: u.email for u in users}

    post_data = []
    for post in posts:
        post_data.append(
            {
                "id": post.id,
                "user_id": str(post.user_id),
                "caption": post.caption,
                "url": post.url,
                "file_type": post.file_type,
                "file_name": post.file_name,
                "created_at": post.created_at.isoformat(),
                "is_owner": post.user_id == user.id,
                "email": user_dict.get(post.user_id, "Unknown")
            }
        )
    return {"posts": post_data}


@app.delete("/posts/{post_id}")
async def delete_post(
    post_id: str,
    session: AsyncSession = Depends(get_async_session),
    user = Depends(current_active_user)
    ):
    try:
        result = await session.execute(select(Posts).where(Posts.id == post_id))
        post = result.scalar_one_or_none()

        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        
        if post.user_id != user.id:
            raise HTTPException(status_code=403, detail="Not authorized to delete this post")
        
        await session.delete(post)
        await session.commit()

        return {"Success": True, "message": "Post deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


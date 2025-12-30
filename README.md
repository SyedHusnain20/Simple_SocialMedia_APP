# Social Media CRUD Application

A simple social media platform built with FastAPI, SQLAlchemy, and Streamlit that allows users to create, view, and delete posts with photos, videos, and captions.

## Features

- **User Authentication & Authorization** - Secure login and registration system
- **Create Posts** - Share photos or videos with captions
- **View Feed** - See all posts from other users in a centralized feed
- **Delete Posts** - Remove your own posts
- **Media Support** - Upload and display images and videos
- **Real-time Updates** - Dynamic feed that shows the latest posts

## Tech Stack

### Backend
- **FastAPI** - High-performance Python web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM for database management
- **SQLite/PostgreSQL** - Database (specify which one you're using)

### Frontend
- **Streamlit** - Interactive web application framework for the user interface

### Authentication
- JWT (JSON Web Tokens) or session-based authentication
- Password hashing for secure credential storage

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/social-media-app.git
cd social-media-app
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Initialize the database**
```bash
python init_db.py
```

6. **Run the FastAPI backend**
```bash
uvicorn main:app --reload --port 8000
```

7. **Run the Streamlit frontend** (in a new terminal)
```bash
streamlit run app.py
```

8. **Access the application**
- Frontend: http://localhost:8501
- API Documentation: http://localhost:8007/docs

## Project Structure

```
social-media-app/
│
├── backend/
│   ├── main.py              # FastAPI application entry point
│   ├── models.py            # SQLAlchemy database models
│   ├── schemas.py           # Pydantic schemas for validation
│   ├── auth.py              # Authentication logic
│   └── database.py          # Database connection setup
│
├── frontend/
│   └── app.py               # Streamlit application
│
├── uploads/                 # Directory for uploaded media files
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (not in git)
├── .env.example             # Example environment variables
└── README.md                # This file
```

## API Endpoints

### Authentication
- `POST /register` - Create a new user account
- `POST /login` - Authenticate user and receive token

### Posts
- `GET /posts` - Retrieve all posts (feed)
- `POST /posts` - Create a new post (authenticated)
- `GET /posts/{post_id}` - Get a specific post
- `DELETE /posts/{post_id}` - Delete a post (owner only)

### Users
- `GET /users/me` - Get current user information
- `GET /users/{user_id}` - Get user profile

## Usage

1. **Register an account** - Create a new user account with email and password
2. **Login** - Authenticate with your credentials
3. **Create a post** - Upload a photo or video with a caption
4. **Browse feed** - View posts from all users
5. **Delete posts** - Remove your own posts from the feed

## Database Schema

### Users Table
- `id` - Primary key
- `username` - Unique username
- `email` - User email
- `hashed_password` - Encrypted password
- `created_at` - Account creation timestamp

### Posts Table
- `id` - Primary key
- `user_id` - Foreign key to Users
- `caption` - Post text content
- `media_url` - Path to uploaded media file
- `media_type` - Type of media (image/video)
- `created_at` - Post creation timestamp

## Configuration

Create a `.env` file in the root directory with the following variables:

```env
DATABASE_URL=sqlite:///./social_media.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
UPLOAD_DIR=./uploads
```

## Security Features

- Password hashing using bcrypt
- JWT token-based authentication
- Protected API endpoints requiring authentication
- Authorization checks for post deletion (users can only delete their own posts)
- Input validation using Pydantic schemas

## Future Enhancements

- [ ] Like and comment functionality
- [ ] User profiles with bio and profile pictures
- [ ] Follow/unfollow system
- [ ] Personalized feed based on the following
- [ ] Search functionality
- [ ] Notifications
- [ ] Post editing
- [ ] Image filters and editing tools
- [ ] Direct messaging
- [ ] Hashtags and trending topics

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Contact

Your Name - Sayyedhusnain01@gmail.com

Project Link: https://github.com/SyedHusnain20/Simple_SocialMedia_APP.git

## Acknowledgments

- FastAPI documentation
- Streamlit documentation
- SQLAlchemy documentation

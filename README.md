# Project Management System API

A FastAPI-based project management system with JWT authentication, role-based access control, and PostgreSQL database using SQLAlchemy ORM.

## Features

- 🔐 JWT Authentication
- 👤 User Management (Admin can create users)
- 📋 Project CRUD Operations
- 🔒 Role-Based Access Control (Admin & User roles)
- 📚 Interactive API Documentation (Swagger)
- 🗄️ PostgreSQL Database with SQLAlchemy ORM
- 🌐 CORS Support

## Technology Stack

- **Framework**: FastAPI 0.104.1
- **Database**: PostgreSQL (via Supabase)
- **ORM**: SQLAlchemy 2.0.23
- **Authentication**: JWT with python-jose
- **Password Hashing**: Passlib with bcrypt
- **Server**: Uvicorn

## Prerequisites

- Python 3.8+
- PostgreSQL database (or Supabase account)
- pip (Python package manager)

## Setup Instructions

### 1. Clone the Repository

```bash
cd /root/myproject
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Supabase (Recommended)

1. Go to [supabase.com](https://supabase.com)
2. Create a new project
3. Go to Settings → Database → Connection string
4. Copy the PostgreSQL connection string
5. Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

6. Update `.env` with your Supabase credentials:

```env
DATABASE_URL=postgresql://[user]:[password]@[host]:[port]/[database]
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=admin123
```

### 5. Initialize Database

```bash
python -c "from app.database import Base, engine; from app.models import *; Base.metadata.create_all(bind=engine)"
```

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## API Endpoints

### Authentication
- `POST /auth/login` - Login with email and password

### Users (Admin Only)
- `POST /users/` - Create a new user
- `GET /users/` - List all users
- `GET /users/me` - Get current user info

### Projects
- `POST /projects/` - Create a new project
- `GET /projects/` - Get all user projects
- `GET /projects/{project_id}` - Get a specific project
- `PUT /projects/{project_id}` - Update a project
- `DELETE /projects/{project_id}` - Delete a project

## Usage Examples

### 1. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "admin@example.com",
    "username": "admin",
    "is_admin": true
  }
}
```

### 2. Create a User (Admin Only)

```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{
    "email": "user@example.com",
    "username": "user1",
    "password": "password123"
  }'
```

### 3. Create a Project

```bash
curl -X POST "http://localhost:8000/projects/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{
    "title": "My Project",
    "description": "A sample project",
    "status": "active"
  }'
```

### 4. Get All User Projects

```bash
curl -X GET "http://localhost:8000/projects/" \
  -H "Authorization: Bearer <access_token>"
```

### 5. Update a Project

```bash
curl -X PUT "http://localhost:8000/projects/1" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{
    "title": "Updated Project Name",
    "status": "completed"
  }'
```

### 6. Delete a Project

```bash
curl -X DELETE "http://localhost:8000/projects/1" \
  -H "Authorization: Bearer <access_token>"
```

## Project Structure

```
project-management-system/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py               # Configuration & settings
│   ├── database.py             # SQLAlchemy setup
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py            # User model
│   │   └── project.py         # Project model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py            # User Pydantic schemas
│   │   └── project.py         # Project Pydantic schemas
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── user.py            # User database operations
│   │   └── project.py         # Project database operations
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py            # Authentication endpoints
│   │   ├── users.py           # User endpoints
│   │   └── projects.py        # Project endpoints
│   └── utils/
│       ├── __init__.py
│       ├── security.py        # JWT & password utilities
│       └── dependencies.py    # Dependency injection
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## Database Schema

### Users Table
- `id` (Primary Key)
- `email` (Unique)
- `username` (Unique)
- `hashed_password`
- `is_admin` (Boolean)
- `is_active` (Boolean)
- `created_at`
- `updated_at`

### Projects Table
- `id` (Primary Key)
- `title`
- `description`
- `status` (active, archived, completed)
- `owner_id` (Foreign Key to Users)
- `created_at`
- `updated_at`

## Security Features

- ✅ Password hashing with bcrypt
- ✅ JWT token-based authentication
- ✅ Role-based access control (Admin/User)
- ✅ Bearer token authentication
- ✅ CORS protection
- ✅ Input validation with Pydantic
- ✅ SQL injection protection via SQLAlchemy ORM

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/db` |
| `SECRET_KEY` | JWT secret key | `your-secret-key` |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | `30` |
| `ADMIN_EMAIL` | Initial admin email | `admin@example.com` |
| `ADMIN_PASSWORD` | Initial admin password | `admin123` |

## Troubleshooting

### Database Connection Error
- Verify `DATABASE_URL` in `.env` file
- Check PostgreSQL/Supabase server is running
- Ensure credentials are correct

### JWT Token Error
- Ensure `SECRET_KEY` is set in `.env`
- Check token expiration time
- Verify Bearer token format in headers

### Port Already in Use
```bash
# Run on different port
uvicorn app.main:app --reload --port 8001
```

## Future Enhancements

- User profile pictures
- Project team collaboration
- Task management within projects
- Email notifications
- Audit logging
- Rate limiting
- API key authentication
- Refresh token implementation

## License

MIT License

## Support

For issues or questions, please create an issue in the repository.

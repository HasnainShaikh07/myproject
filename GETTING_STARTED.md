# Getting Started with Project Management System

Welcome! This guide will help you get up and running with the FastAPI Project Management System in under 5 minutes.

## Quick Start (3 Steps)

### 1. Clone and Setup

```bash
cd /root/myproject

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Database

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your database URL
# Option A: Use Supabase (Recommended)
# DATABASE_URL=postgresql://postgres:password@host.supabase.co:5432/postgres

# Option B: Use Docker (Local PostgreSQL)
# DATABASE_URL=postgresql://postgres:postgres@localhost:5432/project_management
```

### 3. Run Application

```bash
# Initialize database and create admin user
python init_db.py

# Start the server
uvicorn app.main:app --reload
```

Server will start at: **http://localhost:8000**

## API Documentation

Once running, visit:
- **Interactive Docs**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## First Steps

### 1. Login as Admin

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

Copy the `access_token` from the response.

### 2. Create a New User

```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "email": "user@example.com",
    "username": "john_doe",
    "password": "secure_password_123"
  }'
```

### 3. Create a Project

Login as the new user, then:

```bash
curl -X POST "http://localhost:8000/projects/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer USER_TOKEN_HERE" \
  -d '{
    "title": "My First Project",
    "description": "Building something awesome",
    "status": "active"
  }'
```

### 4. Manage Projects

```bash
# Get all your projects
curl -X GET "http://localhost:8000/projects/" \
  -H "Authorization: Bearer USER_TOKEN_HERE"

# Update a project
curl -X PUT "http://localhost:8000/projects/1" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer USER_TOKEN_HERE" \
  -d '{
    "title": "Updated Title",
    "status": "completed"
  }'

# Delete a project
curl -X DELETE "http://localhost:8000/projects/1" \
  -H "Authorization: Bearer USER_TOKEN_HERE"
```

## Database Options

### Option 1: Supabase (Recommended for Production)

1. Sign up at https://supabase.com
2. Create a new project
3. Copy the PostgreSQL connection string
4. Update `.env` with the connection string
5. Run: `python init_db.py`

**See [SUPABASE_SETUP.md](SUPABASE_SETUP.md) for detailed instructions**

### Option 2: Docker (Recommended for Development)

```bash
# Start PostgreSQL and API together
docker-compose up

# The database will be available at:
# postgresql://postgres:postgres@localhost:5432/project_management
```

### Option 3: Local PostgreSQL

```bash
# Install PostgreSQL and create database
createdb project_management

# Update .env:
DATABASE_URL=postgresql://postgres:password@localhost:5432/project_management

# Run:
python init_db.py
```

## Project Structure

```
project-management-system/
├── app/                      # Main application package
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Configuration management
│   ├── database.py          # Database setup
│   ├── models/              # SQLAlchemy ORM models
│   │   ├── user.py
│   │   └── project.py
│   ├── schemas/             # Pydantic request/response schemas
│   │   ├── user.py
│   │   └── project.py
│   ├── routes/              # API endpoints
│   │   ├── auth.py         # Authentication
│   │   ├── users.py        # User management
│   │   └── projects.py     # Project management
│   ├── crud/                # Database operations
│   │   ├── user.py
│   │   └── project.py
│   └── utils/               # Utilities
│       ├── security.py     # JWT & password handling
│       └── dependencies.py # Dependency injection
├── init_db.py               # Database initialization script
├── run.sh                   # Quick start script
├── requirements.txt         # Python dependencies
├── .env.example            # Environment template
├── Dockerfile              # Docker image
├── docker-compose.yml      # Docker Compose setup
└── README.md              # Full documentation
```

## Key Features

✅ **Authentication**: JWT-based token authentication  
✅ **Authorization**: Role-based access control (Admin/User)  
✅ **User Management**: Admins can create users  
✅ **Project CRUD**: Full Create, Read, Update, Delete operations  
✅ **Database**: PostgreSQL with SQLAlchemy ORM  
✅ **API Docs**: Interactive Swagger documentation  
✅ **Security**: Password hashing with bcrypt  
✅ **CORS**: Cross-origin resource sharing enabled  

## Common Commands

```bash
# Development with auto-reload
uvicorn app.main:app --reload

# Production
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Run with Docker
docker-compose up

# Quick start script
./run.sh

# Initialize database
python init_db.py
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `SECRET_KEY` | JWT signing key | Required |
| `ALGORITHM` | JWT algorithm | HS256 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | 30 |
| `ADMIN_EMAIL` | Initial admin email | admin@example.com |
| `ADMIN_PASSWORD` | Initial admin password | admin123 |

## API Endpoints Summary

### Authentication
- `POST /auth/login` - Login with email and password

### Users (Admin Only)
- `POST /users/` - Create a new user
- `GET /users/` - List all users
- `GET /users/me` - Get current user info

### Projects
- `POST /projects/` - Create a project
- `GET /projects/` - Get user's projects
- `GET /projects/{id}` - Get a specific project
- `PUT /projects/{id}` - Update a project
- `DELETE /projects/{id}` - Delete a project

### Health
- `GET /health` - Health check
- `GET /` - Welcome message

## Troubleshooting

### Database Connection Failed
- Check `.env` file has correct `DATABASE_URL`
- Verify database server is running
- Ensure credentials are correct

### Port Already in Use
```bash
uvicorn app.main:app --reload --port 8001
```

### Permission Denied Error
```bash
chmod +x run.sh
```

### Module Not Found
```bash
# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## Next Steps

1. **Read Full Documentation**: See [README.md](README.md)
2. **API Examples**: Check [API_EXAMPLES.md](API_EXAMPLES.md)
3. **Supabase Setup**: Follow [SUPABASE_SETUP.md](SUPABASE_SETUP.md)
4. **Customize**: Modify models, add fields, extend features
5. **Deploy**: Use Docker or your favorite hosting platform

## Support & Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/
- **JWT Docs**: https://jwt.io/
- **Supabase Docs**: https://supabase.com/docs

## License

MIT License - Feel free to use and modify!

---

**Ready to start?** Run:
```bash
python init_db.py && uvicorn app.main:app --reload
```

Then visit: **http://localhost:8000/docs**

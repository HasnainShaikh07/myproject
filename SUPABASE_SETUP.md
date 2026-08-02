# Supabase Setup Guide

This guide will help you set up the Project Management System with Supabase PostgreSQL database.

## Prerequisites

- Supabase account (free at https://supabase.com)
- Python 3.8+

## Step 1: Create a Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Click "Sign Up" or "Sign In"
3. Click "New Project" or "Create a new project"
4. Fill in the project details:
   - **Project name**: `project-management`
   - **Database password**: Choose a strong password (save this!)
   - **Region**: Select closest to your location
5. Click "Create new project" and wait for it to initialize (2-3 minutes)

## Step 2: Get Database Connection String

1. Once the project is created, navigate to the project dashboard
2. Click on "Settings" (bottom left)
3. Click on "Database" in the left menu
4. Under "Connection string", select "URI"
5. Copy the PostgreSQL connection string
   - Replace `[YOUR-PASSWORD]` with the password you created
   - The format should be: `postgresql://postgres:[PASSWORD]@[HOST]:[PORT]/postgres`

Example:
```
postgresql://postgres:mypassword@db.abcdefghijklmnop.supabase.co:5432/postgres
```

## Step 3: Configure Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Open `.env` and update with your Supabase credentials:
```env
# Your Supabase connection string
DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@[YOUR-HOST]:[PORT]/postgres

# JWT Configuration (change these!)
SECRET_KEY=your-super-secret-key-minimum-32-characters-long-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Admin user (these will be created on first run)
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=admin123
```

**⚠️ Security Note:** Never commit `.env` to version control. It's already in `.gitignore`.

## Step 4: Install Dependencies

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Step 5: Initialize Database

```bash
python init_db.py
```

This will:
- Create all necessary tables (users and projects)
- Create the initial admin user with credentials from `.env`

Expected output:
```
✅ Admin user created: admin@example.com
✅ Database initialized successfully
```

## Step 6: Run the Application

```bash
uvicorn app.main:app --reload
```

The API will start at `http://localhost:8000`

Visit http://localhost:8000/docs for interactive API documentation.

## Step 7: Login

1. Open http://localhost:8000/docs
2. Click "Try it out" on the `/auth/login` endpoint
3. Enter credentials:
   ```json
   {
     "email": "admin@example.com",
     "password": "admin123"
   }
   ```
4. Click "Execute"
5. Copy the `access_token` from the response

## Step 8: Create a User (Optional)

1. In the Swagger UI, click "Authorize" (top right)
2. Paste the token in the format: `Bearer your-token-here`
3. Click "Authorize"
4. Try the `/users/` endpoint to create a new user:
   ```json
   {
     "email": "user@example.com",
     "username": "user1",
     "password": "password123"
   }
   ```

## Verify Supabase Connection

You can verify the connection by checking the database in Supabase:

1. Go to Supabase dashboard
2. Click on "SQL Editor" in the left menu
3. Run this query to see users:
   ```sql
   SELECT * FROM users;
   ```

## Troubleshooting

### Connection Error: "could not connect to server"

- Verify connection string in `.env`
- Check if password contains special characters (they might need URL encoding)
- Ensure your IP is allowed in Supabase firewall

### "password authentication failed"

- Re-enter the database password correctly
- Remember the password is case-sensitive
- Regenerate the password if forgotten

### Tables not created

1. Run initialization again:
   ```bash
   python init_db.py
   ```

2. Or manually create tables in Supabase SQL Editor:
   ```sql
   CREATE TABLE IF NOT EXISTS users (
     id SERIAL PRIMARY KEY,
     email VARCHAR UNIQUE NOT NULL,
     username VARCHAR UNIQUE NOT NULL,
     hashed_password VARCHAR NOT NULL,
     is_admin BOOLEAN DEFAULT false,
     is_active BOOLEAN DEFAULT true,
     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
     updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE IF NOT EXISTS projects (
     id SERIAL PRIMARY KEY,
     title VARCHAR NOT NULL,
     description TEXT,
     status VARCHAR DEFAULT 'active',
     owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
     updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_users_email ON users(email);
   CREATE INDEX idx_users_username ON users(username);
   CREATE INDEX idx_projects_owner_id ON projects(owner_id);
   ```

### "relation 'users' does not exist"

This means the tables weren't created. Run:
```bash
python init_db.py
```

### CORS Issues

The application has CORS enabled for all origins. If you're still experiencing issues:

1. Check browser console for specific error messages
2. Verify the API is accessible at `http://localhost:8000/health`
3. Make sure authorization headers are being sent correctly

## Next Steps

1. Read the [README.md](README.md) for full documentation
2. Check [API_EXAMPLES.md](API_EXAMPLES.md) for API usage examples
3. Explore the code structure in the `app/` directory

## Additional Resources

- [Supabase Documentation](https://supabase.com/docs)
- [SQLAlchemy ORM Documentation](https://docs.sqlalchemy.org/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [JWT Documentation](https://jwt.io/)

## Production Deployment

For production deployment with Supabase:

1. Change `SECRET_KEY` to a strong random string
2. Update `ACCESS_TOKEN_EXPIRE_MINUTES` as needed
3. Set appropriate CORS origins
4. Use environment variables for sensitive data
5. Enable HTTPS only
6. Consider adding rate limiting
7. Set up monitoring and logging

Example production `.env`:
```env
DATABASE_URL=postgresql://postgres:[PASSWORD]@[HOST]:[PORT]/postgres
SECRET_KEY=your-production-secret-key-min-32-chars-random
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ADMIN_EMAIL=admin@yourdomain.com
ADMIN_PASSWORD=use-a-strong-password-here
```

Then deploy using your preferred platform:
- Heroku
- Railway
- PythonAnywhere
- AWS Lambda + RDS
- Digital Ocean
- Render

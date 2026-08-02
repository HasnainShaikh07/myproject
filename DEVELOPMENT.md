# Development Guide

This guide helps you extend and customize the Project Management System.

## Adding a New Feature

### Example: Add Project Tags

#### Step 1: Create the Model

Edit `app/models/project.py`:

```python
from sqlalchemy import Table, Column, Integer, String, ForeignKey

# Association table for many-to-many relationship
project_tags = Table(
    'project_tags',
    Base.metadata,
    Column('project_id', Integer, ForeignKey('projects.id'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)

class Tag(Base):
    __tablename__ = "tags"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    projects = relationship("Project", secondary=project_tags, back_populates="tags")

# Update Project model:
class Project(Base):
    # ... existing code ...
    tags = relationship("Tag", secondary=project_tags, back_populates="projects")
```

#### Step 2: Create Schemas

Edit `app/schemas/project.py`:

```python
class TagBase(BaseModel):
    name: str

class TagCreate(TagBase):
    pass

class TagResponse(TagBase):
    id: int
    
    class Config:
        from_attributes = True

class ProjectResponse(BaseModel):
    # ... existing fields ...
    tags: list[TagResponse] = []
```

#### Step 3: Create CRUD Operations

Edit `app/crud/project.py`:

```python
def add_tag_to_project(db: Session, project_id: int, tag_id: int):
    project = db.query(Project).filter(Project.id == project_id).first()
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    
    if project and tag:
        project.tags.append(tag)
        db.commit()
        return project
    return None

def create_tag(db: Session, tag: TagCreate) -> Tag:
    db_tag = Tag(name=tag.name)
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag
```

#### Step 4: Add Routes

Edit `app/routes/projects.py`:

```python
@router.post("/tags/", tags=["tags"])
def create_tag(
    tag: TagCreate,
    admin_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    return crud.create_tag(db, tag)

@router.post("/{project_id}/tags/{tag_id}")
def add_tag_to_project(
    project_id: int,
    tag_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = crud.get_project_by_id(db, project_id)
    if not project or project.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return crud.add_tag_to_project(db, project_id, tag_id)
```

## File Organization

### Adding New Routes

1. Create `app/routes/new_feature.py`
2. Import and include in `app/main.py`:
   ```python
   from app.routes import new_feature
   app.include_router(new_feature.router)
   ```

### Adding New Models

1. Create in `app/models/`
2. Import in `app/models/__init__.py`
3. Create corresponding schemas in `app/schemas/`
4. Create CRUD operations in `app/crud/`

### Database Migrations

For production, use Alembic for migrations:

```bash
pip install alembic
alembic init migrations
alembic revision --autogenerate -m "Add tags table"
alembic upgrade head
```

## Testing

### Create Tests

Create `tests/test_auth.py`:

```python
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal

client = TestClient(app)

def test_login_success():
    response = client.post(
        "/auth/login",
        json={"email": "admin@example.com", "password": "admin123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_invalid_credentials():
    response = client.post(
        "/auth/login",
        json={"email": "admin@example.com", "password": "wrong"}
    )
    assert response.status_code == 401
```

Run tests:
```bash
pip install pytest pytest-asyncio
pytest
```

## Adding Authentication to New Routes

```python
from app.utils.dependencies import get_current_user, get_admin_user

@router.post("/protected")
def protected_route(current_user: User = Depends(get_current_user)):
    return {"message": f"Hello {current_user.username}"}

@router.post("/admin-only")
def admin_route(admin_user: User = Depends(get_admin_user)):
    return {"message": "Admin access granted"}
```

## Validating Input

Use Pydantic for input validation:

```python
from pydantic import BaseModel, Field, EmailStr, validator

class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8)
    
    @validator('username')
    def username_alphanumeric(cls, v):
        assert v.isalnum(), 'must be alphanumeric'
        return v
```

## Custom Exceptions

Create `app/exceptions.py`:

```python
from fastapi import HTTPException, status

class ProjectNotFoundError(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

class UnauthorizedError(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )
```

## Adding Logging

```python
import logging

logger = logging.getLogger(__name__)

@router.post("/projects/")
def create_project(project: ProjectCreate, current_user: User = Depends(get_current_user)):
    logger.info(f"User {current_user.id} creating project: {project.title}")
    # ... code ...
    logger.debug(f"Project created with ID: {db_project.id}")
    return db_project
```

## Environment-Specific Configuration

Update `app/config.py`:

```python
from enum import Enum

class Environment(str, Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"
    TESTING = "testing"

class Settings(BaseSettings):
    ENVIRONMENT: Environment = Environment.DEVELOPMENT
    DEBUG: bool = ENVIRONMENT == Environment.DEVELOPMENT
    
    class Config:
        env_file = ".env"
```

## Performance Optimization

### Database Indexing

Already included in models:
```python
email = Column(String, unique=True, index=True)  # Creates index
```

### Query Optimization

Use eager loading to avoid N+1 queries:
```python
from sqlalchemy.orm import joinedload

projects = db.query(Project).options(joinedload(Project.owner)).all()
```

### Caching

Add caching with Redis:

```bash
pip install redis aioredis
```

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_cached_project(project_id: int):
    # Cache results
    pass
```

## Error Handling

Create `app/utils/exceptions.py`:

```python
from fastapi import HTTPException, status

def raise_not_found(resource: str):
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"{resource} not found"
    )

def raise_unauthorized():
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Not authorized"
    )
```

## Monitoring & Logging

Add structured logging:

```python
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# In routes:
logger.info(f"User login: {user.email}")
logger.error(f"Database error: {str(e)}")
```

## Production Checklist

- [ ] Change `SECRET_KEY` to a strong random value
- [ ] Set `DEBUG = False`
- [ ] Update CORS origins to specific domains
- [ ] Set up proper logging
- [ ] Enable HTTPS only
- [ ] Add rate limiting
- [ ] Configure database connection pooling
- [ ] Set up monitoring and alerts
- [ ] Use environment variables for all secrets
- [ ] Test thoroughly before deployment

## Deployment

### Docker

```bash
# Build image
docker build -t project-management .

# Run container
docker run -e DATABASE_URL=... -p 8000:8000 project-management
```

### Docker Compose

```bash
docker-compose up --build
```

### Cloud Platforms

**Heroku:**
```bash
heroku create
git push heroku main
```

**Railway:**
```bash
railway up
```

**PythonAnywhere:**
- Upload files
- Configure WSGI
- Set environment variables

## Common Patterns

### Pagination

```python
@router.get("/projects/")
def list_projects(
    skip: int = 0,
    limit: int = 10,
    current_user: User = Depends(get_current_user)
):
    return get_user_projects(db, current_user.id, skip, limit)
```

### Filtering

```python
@router.get("/projects/")
def list_projects(
    status: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    query = db.query(Project).filter(Project.owner_id == current_user.id)
    if status:
        query = query.filter(Project.status == status)
    return query.all()
```

### Soft Deletes

```python
from datetime import datetime

class Project(Base):
    # ... existing fields ...
    deleted_at = Column(DateTime, nullable=True)

# Only fetch non-deleted
def get_user_projects(db, owner_id):
    return db.query(Project).filter(
        Project.owner_id == owner_id,
        Project.deleted_at.is_(None)
    ).all()
```

## Documentation

Keep API documentation up-to-date:

```python
@router.post("/projects/", 
    summary="Create a new project",
    description="Create a new project for the authenticated user",
    tags=["projects"]
)
def create_project(
    project: ProjectCreate,
    current_user: User = Depends(get_current_user)
):
    """
    Create a project with:
    - **title**: Project title
    - **description**: Project description
    - **status**: active, archived, or completed
    """
    pass
```

## Resources

- [FastAPI Best Practices](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Pydantic Validation](https://docs.pydantic.dev/)
- [Python JWT](https://jwt.io/)

# API Examples

This document provides detailed examples of how to use the Project Management System API.

## Base URL

```
http://localhost:8000
```

## Authentication

All endpoints (except `/auth/login`) require Bearer token authentication.

### Getting a Token

**Request:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhZG1pbkBleGFtcGxlLmNvbSIsImV4cCI6MTcyMzc2NzI5NH0.abc123...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "admin@example.com",
    "username": "admin",
    "is_admin": true
  }
}
```

Save the `access_token` and use it in subsequent requests:

```bash
TOKEN="your-access-token-here"
```

## Authentication Endpoints

### Login

**Endpoint:** `POST /auth/login`

**Request:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

**Response (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 2,
    "email": "user@example.com",
    "username": "user1",
    "is_admin": false
  }
}
```

**Error Responses:**
- `401 Unauthorized`: Invalid email or password
- `403 Forbidden`: User account is inactive

---

## User Management Endpoints

### Create User (Admin Only)

**Endpoint:** `POST /users/`

**Request:**
```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "email": "newuser@example.com",
    "username": "newuser",
    "password": "securepassword123"
  }'
```

**Response (200 OK):**
```json
{
  "id": 3,
  "email": "newuser@example.com",
  "username": "newuser",
  "is_admin": false,
  "is_active": true,
  "created_at": "2024-08-02T10:30:00",
  "updated_at": "2024-08-02T10:30:00"
}
```

**Error Responses:**
- `400 Bad Request`: Email already registered or username already taken
- `403 Forbidden`: Not an admin user

---

### List All Users (Admin Only)

**Endpoint:** `GET /users/?skip=0&limit=100`

**Request:**
```bash
curl -X GET "http://localhost:8000/users/" \
  -H "Authorization: Bearer $TOKEN"
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "email": "admin@example.com",
    "username": "admin",
    "is_admin": true,
    "is_active": true,
    "created_at": "2024-08-02T10:00:00",
    "updated_at": "2024-08-02T10:00:00"
  },
  {
    "id": 2,
    "email": "user@example.com",
    "username": "user1",
    "is_admin": false,
    "is_active": true,
    "created_at": "2024-08-02T10:15:00",
    "updated_at": "2024-08-02T10:15:00"
  }
]
```

---

### Get Current User

**Endpoint:** `GET /users/me`

**Request:**
```bash
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer $TOKEN"
```

**Response (200 OK):**
```json
{
  "id": 2,
  "email": "user@example.com",
  "username": "user1",
  "is_admin": false,
  "is_active": true,
  "created_at": "2024-08-02T10:15:00",
  "updated_at": "2024-08-02T10:15:00"
}
```

---

## Project Management Endpoints

### Create Project

**Endpoint:** `POST /projects/`

**Request:**
```bash
curl -X POST "http://localhost:8000/projects/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "title": "Website Redesign",
    "description": "Redesign the company website with modern UI",
    "status": "active"
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Website Redesign",
  "description": "Redesign the company website with modern UI",
  "status": "active",
  "owner_id": 2,
  "created_at": "2024-08-02T10:45:00",
  "updated_at": "2024-08-02T10:45:00"
}
```

---

### Get All User Projects

**Endpoint:** `GET /projects/?skip=0&limit=100`

**Request:**
```bash
curl -X GET "http://localhost:8000/projects/" \
  -H "Authorization: Bearer $TOKEN"
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Website Redesign",
    "description": "Redesign the company website with modern UI",
    "status": "active",
    "owner_id": 2,
    "created_at": "2024-08-02T10:45:00",
    "updated_at": "2024-08-02T10:45:00"
  },
  {
    "id": 2,
    "title": "Mobile App Development",
    "description": "Develop native mobile app for iOS and Android",
    "status": "active",
    "owner_id": 2,
    "created_at": "2024-08-02T11:00:00",
    "updated_at": "2024-08-02T11:00:00"
  }
]
```

---

### Get Specific Project

**Endpoint:** `GET /projects/{project_id}`

**Request:**
```bash
curl -X GET "http://localhost:8000/projects/1" \
  -H "Authorization: Bearer $TOKEN"
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Website Redesign",
  "description": "Redesign the company website with modern UI",
  "status": "active",
  "owner_id": 2,
  "created_at": "2024-08-02T10:45:00",
  "updated_at": "2024-08-02T10:45:00"
}
```

**Error Responses:**
- `404 Not Found`: Project not found
- `403 Forbidden`: Not authorized to access this project

---

### Update Project

**Endpoint:** `PUT /projects/{project_id}`

**Request:**
```bash
curl -X PUT "http://localhost:8000/projects/1" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "title": "Website Redesign v2",
    "status": "completed"
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Website Redesign v2",
  "description": "Redesign the company website with modern UI",
  "status": "completed",
  "owner_id": 2,
  "created_at": "2024-08-02T10:45:00",
  "updated_at": "2024-08-02T11:30:00"
}
```

**Note:** Only fields that need to be updated should be included in the request body. Omitted fields remain unchanged.

---

### Delete Project

**Endpoint:** `DELETE /projects/{project_id}`

**Request:**
```bash
curl -X DELETE "http://localhost:8000/projects/1" \
  -H "Authorization: Bearer $TOKEN"
```

**Response (200 OK):**
```json
{
  "message": "Project deleted successfully"
}
```

**Error Responses:**
- `404 Not Found`: Project not found
- `403 Forbidden`: Not authorized to delete this project

---

## Health Check

### Health Check

**Endpoint:** `GET /health`

**Request:**
```bash
curl -X GET "http://localhost:8000/health"
```

**Response (200 OK):**
```json
{
  "status": "healthy"
}
```

---

## HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid input data |
| 401 | Unauthorized - Missing or invalid token |
| 403 | Forbidden - Not enough permissions |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error - Server error |

---

## Common Errors

### Missing Authorization Header
```json
{
  "detail": "Not authenticated"
}
```

### Invalid Token
```json
{
  "detail": "Invalid authentication credentials"
}
```

### Expired Token
```json
{
  "detail": "Invalid authentication credentials"
}
```

### Insufficient Permissions
```json
{
  "detail": "Not enough permissions"
}
```

### Resource Not Found
```json
{
  "detail": "Project not found"
}
```

---

## Testing with Python Requests

```python
import requests

# Base URL
BASE_URL = "http://localhost:8000"

# Login
login_response = requests.post(
    f"{BASE_URL}/auth/login",
    json={
        "email": "admin@example.com",
        "password": "admin123"
    }
)
token = login_response.json()["access_token"]
headers = {"Authorization": f"Bearer {token}"}

# Create a project
create_response = requests.post(
    f"{BASE_URL}/projects/",
    headers=headers,
    json={
        "title": "My Project",
        "description": "A test project",
        "status": "active"
    }
)
project = create_response.json()
print(f"Created project with ID: {project['id']}")

# Get all projects
list_response = requests.get(
    f"{BASE_URL}/projects/",
    headers=headers
)
projects = list_response.json()
print(f"Total projects: {len(projects)}")

# Update a project
update_response = requests.put(
    f"{BASE_URL}/projects/{project['id']}",
    headers=headers,
    json={"status": "completed"}
)
updated = update_response.json()
print(f"Updated project status to: {updated['status']}")

# Delete a project
delete_response = requests.delete(
    f"{BASE_URL}/projects/{project['id']}",
    headers=headers
)
print(delete_response.json())
```

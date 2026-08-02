from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes import auth, users, projects

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Project Management System",
    description="A FastAPI-based project management system with JWT authentication",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(projects.router)

@app.get("/", tags=["health"])
def read_root():
    return {
        "message": "Welcome to Project Management System",
        "docs": "/docs",
        "openapi": "/openapi.json"
    }

@app.get("/health", tags=["health"])
def health_check():
    return {"status": "healthy"}

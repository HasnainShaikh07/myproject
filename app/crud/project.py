from sqlalchemy.orm import Session
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate

def create_project(db: Session, project: ProjectCreate, owner_id: int) -> Project:
    db_project = Project(
        title=project.title,
        description=project.description,
        status=project.status,
        owner_id=owner_id
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def get_project_by_id(db: Session, project_id: int) -> Project | None:
    return db.query(Project).filter(Project.id == project_id).first()

def get_user_projects(db: Session, owner_id: int, skip: int = 0, limit: int = 100) -> list[Project]:
    return db.query(Project).filter(Project.owner_id == owner_id).offset(skip).limit(limit).all()

def update_project(db: Session, project_id: int, project_update: ProjectUpdate) -> Project | None:
    db_project = db.query(Project).filter(Project.id == project_id).first()
    if not db_project:
        return None

    update_data = project_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_project, key, value)

    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def delete_project(db: Session, project_id: int) -> bool:
    db_project = db.query(Project).filter(Project.id == project_id).first()
    if not db_project:
        return False

    db.delete(db_project)
    db.commit()
    return True

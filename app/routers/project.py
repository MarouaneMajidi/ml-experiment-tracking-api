# GET /projects/
# POST /projects/
# GET /projects/{project_id}
# DELETE /projects/{project_id}

from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import select
from app.db import SessionDep
from app.models.models import Project,User
from app.utility.jwt import get_current_active_user
from typing import Annotated,List
from app.schemas.project import ProjectRes,ProjectSent


router = APIRouter(
    prefix="/projects",
    tags=["projects"],
    responses={404: {"description": "Not found"}},
)



@router.get('/',response_model=List[ProjectRes])
def get_all(
    current_user: Annotated[User, Depends(get_current_active_user)],
    session: SessionDep):

    statement = select(Project).where(Project.user_id == current_user.id)
    projects = session.exec(statement)
    return projects

@router.post('/',response_model=ProjectRes)
def add_project(request:ProjectSent,session: SessionDep,
                current_user: Annotated[User, Depends(get_current_active_user)]):
    project_orm = Project(**request.model_dump(),user_id=current_user.id)
    session.add(project_orm)
    session.commit()
    session.refresh(project_orm)
    return project_orm


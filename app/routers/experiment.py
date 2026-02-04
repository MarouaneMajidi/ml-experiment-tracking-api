# GET /experiments/{experiment_id}
# POST /experiments/{project_id}/experiments
# GET /experiments/{project_id}/experiments
 
from fastapi import APIRouter, HTTPException, Depends, status
from sqlmodel import select
from app.db import SessionDep
from app.models.models import User, Experiment,Project
from app.utility.jwt import get_current_active_user
from typing import Annotated
from app.schemas.experiment import ExperimentRes,ExperimentSent

router = APIRouter(
    prefix='/experiments',
    tags=['experiments']
)


@router.get('/{experiment_id}',response_model=ExperimentRes)
def get_experiment(experiment_id:int,
                   session: SessionDep,
                   current_user: Annotated[User, Depends(get_current_active_user)]):
    statement = select(Experiment).where(Experiment.id == experiment_id)
    exp = session.exec(statement).first()
    if not exp:
        raise HTTPException(status_code=404,detail='not found')
    if exp.project.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='not your project')
    return exp


@router.post('/{project_id}/experiments',response_model=ExperimentRes)
def add_experiment(project_id:int,
                   exp_request:ExperimentSent,
                   session:SessionDep,
                   current_user: Annotated[User, Depends(get_current_active_user)]):
    statement = (select(Project).where(Project.id == project_id))
    project_user = session.exec(statement).first()
    if not project_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'no project with this id {project_id}')
    if project_user.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='not your project')
    
    exp = Experiment(**exp_request.model_dump(),project_id=project_id)
    session.add(exp)
    session.commit()
    session.refresh(exp)
    return exp

@router.get('/{project_id}/experiments',response_model=list[ExperimentRes])
def get_experiments(project_id:int,
                    session:SessionDep,
                    current_user: Annotated[User, Depends(get_current_active_user)]):
    statement = (
    select(Experiment)
    .join(Experiment.project)  
    .where(Project.user_id == current_user.id)
    .where(Experiment.project_id == project_id)
    )
    experiments = session.exec(statement)
    return experiments
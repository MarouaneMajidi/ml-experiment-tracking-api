# GET /projects/
# POST /projects/
# GET /projects/{project_id}
# DELETE /projects/{project_id}

from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from app.db import SessionDep
from app.models import Project




router = APIRouter(
    prefix="/projects",
    tags=["projects"],
    responses={404: {"description": "Not found"}},
)





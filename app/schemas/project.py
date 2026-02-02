from pydantic import BaseModel
from datetime import datetime


class ProjectRes(BaseModel):
    id: int
    name: str
    description: str
    category:str
    created_at: datetime


class ProjectSent(BaseModel):
    name: str
    description: str
    category:str
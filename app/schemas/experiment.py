from sqlmodel import SQLModel
from datetime import datetime

class ExperimentRes(SQLModel):
    id:int
    model:str
    parameters:dict
    metrics:dict
    created_at:datetime
    project_id:int


class ExperimentSent(SQLModel):
    model:str
    parameters:dict
    metrics:dict

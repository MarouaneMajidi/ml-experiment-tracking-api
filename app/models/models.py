from typing import List,Dict
from datetime import datetime
from sqlalchemy import func
from sqlmodel import Field, SQLModel , Relationship, Column
from enum import Enum
from sqlalchemy.dialects.postgresql import JSONB

# User (id_User, username_User, email_User, password_User, is_admin_User, created_at_User)

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True, max_length=255)
    password: str = Field(max_length=255)
    is_admin: bool = Field(default=False)
    created_at: datetime = Field(sa_column_kwargs={"server_default": func.now()})

    projects: List["Project"] = Relationship(back_populates="user",cascade_delete=True)



# Project (id_Project, name_Project, description_Project, category_Project,
#  created_at_Project, #id_User)
class project_cat(str,Enum):
    CV = 'CV'
    NLP = 'NLP'
    TS = 'TS'
    RL = 'RL'

class Project(SQLModel, table=True):
    __tablename__ = "projects"
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=30)
    description: str | None = Field(max_length=255)
    category:project_cat
    created_at: datetime = Field(sa_column_kwargs={"server_default": func.now()})
    user_id: int | None = Field(default=None, foreign_key="users.id")

    user: User | None = Relationship(back_populates="projects")

    experiments:List["Experiment"] = Relationship(back_populates="project",cascade_delete=True)

# Experiment (id_Experiment, model_Experiment, parameters_Experiment, metrics_Experiment,
#  created_at_Experiment, #id_Project) 


class Experiment(SQLModel,table=True):
    __tablename__ = "experiments"
    id:int | None = Field(default=None, primary_key=True)
    model:str = Field(max_length=30)
    parameters:Dict = Field(sa_column=Column(JSONB))
    metrics:Dict = Field(sa_column=Column(JSONB))
    created_at:datetime = Field(sa_column_kwargs={"server_default": func.now()})
    project_id: int | None = Field(default=None, foreign_key="projects.id")

    project:Project | None = Relationship(back_populates="experiments")





from typing import List, Optional
from datetime import datetime
from sqlalchemy import func
from sqlmodel import Field, SQLModel 


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True, max_length=255)
    password: str = Field(max_length=255)
    is_admin: bool = Field(default=False)
    created_at: datetime = Field(sa_column_kwargs={"server_default": func.now()})

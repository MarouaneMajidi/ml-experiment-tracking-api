from pydantic import BaseModel


class UserSent(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    username:str
    email:str

class User_conn(BaseModel):
    email:str
    password:str
from pydantic import BaseModel,EmailStr


class UserSent(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    username:str
    email:str

class User_conn(BaseModel):
    email:EmailStr
    password:str
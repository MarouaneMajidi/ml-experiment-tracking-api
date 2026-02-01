from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from app.db import SessionDep
from app.schemas.user import UserSent, UserResponse, User_conn
from app.schemas.token import Token
from app.models.models import User
from app.utility import hash
from app.utility.jwt import  create_access_token,EXPIRE_TIME
from datetime import timedelta
router = APIRouter(
    prefix="/auth",
    tags=["authentification"],
    responses={404: {"description": "Not found"}},
)


@router.post('/sign-up',response_model=UserResponse)
def sign_up(user:UserSent,session: SessionDep):
    statement = select(User).where(User.email == user.email)
    user_exist = session.exec(statement).first()
    if user_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exist") 
    
    user_orm = User(**user.model_dump(exclude={'password'}),
                    password=hash.get_password_hash(user.password))
    session.add(user_orm)
    session.commit()
    session.refresh(user_orm)
    return user_orm

@router.post('/sign-in',response_model=Token)    
def sign_in(user_request:User_conn, session: SessionDep):
    statement = select(User).where(User.email == user_request.email)
    user = session.exec(statement).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="email or password are invalid") 
    if not hash.verify_password(user_request.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="email or password are invalid")
    
    access_token_expires = timedelta(minutes=EXPIRE_TIME)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")
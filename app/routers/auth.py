from fastapi import APIRouter
from app.db import SessionDep
from app.schemas.user import UserSent, UserResponse
from app.models.models import User
from app.utility import hash


router = APIRouter(
    prefix="/auth",
    tags=["authentification"],
    responses={404: {"description": "Not found"}},
)


@router.post('/sign-up',response_model=UserResponse)
def sign_in(user:UserSent,session: SessionDep):
    user_orm = User(**user.model_dump(exclude={'password'}),
                    password=hash.get_password_hash(user.password))
    session.add(user_orm)
    session.commit()
    session.refresh(user_orm)
    return user_orm
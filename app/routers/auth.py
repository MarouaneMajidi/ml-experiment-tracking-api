from fastapi import APIRouter

router = APIRouter(
    prefix="/auth",
    tags=["authentification"],
    responses={404: {"description": "Not found"}},
)


@router.post('/sign-in')
from fastapi import FastAPI
from app.db import create_db_and_tables
from app.routers import auth
from fastapi.security import OAuth2PasswordBearer


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/sign-in")

app = FastAPI()
@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(auth.router)



from fastapi import FastAPI
from app.db import create_db_and_tables
from app.routers import auth, project, experiment
from fastapi.security import OAuth2PasswordBearer
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)


app.include_router(auth.router)
app.include_router(project.router)
app.include_router(experiment.router)



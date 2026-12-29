from contextlib import asynccontextmanager
from fastapi import FastAPI
from routers.post import router as post_router
from database import database
from routers.post import router as post_router

# Database connection
@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()

# App initialization
app = FastAPI(lifespan=lifespan)

# Include routers
app.include_router(post_router)
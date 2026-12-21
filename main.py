from fastapi import FastAPI
from routers.post import router as post_router

# App initialization
app = FastAPI()

# Include routers
app.include_router(post_router)
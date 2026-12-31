from fastapi import FastAPI
from app.routers.auth import router as auth_router

app = FastAPI(
    title="PARAfix API",
    description="Community-driven neighborhood problem reporting platform",
    version="1.0.0"
)

app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "Welcome to PARAfix API!"}
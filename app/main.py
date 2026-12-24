from fastapi import FastAPI

app = FastAPI(
    title="PARAfix API",
    description="Community-driven neighborhood problem reporting platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to PARAfix API!"}
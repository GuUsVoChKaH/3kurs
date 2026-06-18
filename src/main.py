from fastapi import FastAPI
from src.routers import users

app = FastAPI(
    title="Core FastAPI Project",
    description="Scalable template for university laboratory works",
    version="0.1.0"
)

# Підключаємо майбутні модулі (роутери)
app.include_router(users.router)

@app.get("/", tags=["Root"])
async def root():
    return {
        "status": "healthy",
        "message": "FastAPI template successfully initialized"
    }
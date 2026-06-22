from fastapi import FastAPI
from app.api.v1.router import api_router

app = FastAPI(
    title="Advanced FastAPI Application",
    description="Enterprise template structure for university labs",
    version="0.3.0"
)

# Підключаємо глобальний роутер API v1
app.include_router(api_router, prefix="/api/v1")

@app.get("/", tags=["Root Route"])
async def root():
    return {"status": "operational", "version": "v1.0"}
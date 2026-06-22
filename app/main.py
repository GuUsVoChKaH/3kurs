from fastapi import FastAPI

from app.api.v1.router import api_router

app = FastAPI(
    title="FastAPI Project",
    description="A scalable FastAPI project template.",
    version="1.0.0",
)

app.include_router(api_router)


@app.get("/", tags=["Health"])
async def root() -> dict[str, str]:
    return {"status": "ok", "message": "API is running"}

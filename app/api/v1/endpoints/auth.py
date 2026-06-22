from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
async def login() -> dict[str, str]:
    return {"message": "Auth endpoint is ready"}

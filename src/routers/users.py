from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
async def get_users_stub():
    return {"message": "Users domain router is active"}
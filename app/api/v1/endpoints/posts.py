from fastapi import APIRouter

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.get("")
async def list_posts() -> dict[str, str]:
    return {"message": "Posts endpoint is ready"}

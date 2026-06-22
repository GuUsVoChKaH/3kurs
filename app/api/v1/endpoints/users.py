from fastapi import APIRouter, HTTPException, status
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.crud.crud_user import crud_user
from typing import List

router = APIRouter()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: UserCreate):
    if crud_user.get_by_email(user_data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="This email is already registered"
        )
    return crud_user.create(user_data)

@router.get("/", response_model=List[UserResponse])
async def get_all_users():
    return crud_user.get_all()

@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(user_id: int):
    user = crud_user.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User target not found")
    return user

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user_data: UserUpdate):
    updated_user = crud_user.update(user_id, user_data)
    if not updated_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User target not found")
    return updated_user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    success = crud_user.delete(user_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User target not found")
    return None
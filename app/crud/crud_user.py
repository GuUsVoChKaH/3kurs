from app.schemas.user import UserCreate, UserUpdate

# Ізольована In-Memory база даних всередині сервісного шару
USER_DB = {}
current_id = 1

class CRUDUser:
    def get_all(self):
        return list(USER_DB.values())

    def get_by_id(self, user_id: int):
        return USER_DB.get(user_id)

    def get_by_email(self, email: str):
        for user in USER_DB.values():
            if user["email"] == email:
                return user
        return None

    def create(self, user_data: UserCreate):
        global current_id
        new_user = {
            "id": current_id,
            "username": user_data.username,
            "email": user_data.email,
            "is_active": user_data.is_active
        }
        USER_DB[current_id] = new_user
        current_id += 1
        return new_user

    def update(self, user_id: int, user_data: UserUpdate):
        if user_id not in USER_DB:
            return None
        stored_user = USER_DB[user_id]
        update_data = user_data.model_dump(exclude_unset=True)
        
        for key, value in update_data.items():
            stored_user[key] = value
            
        USER_DB[user_id] = stored_user
        return stored_user

    def delete(self, user_id: int):
        if user_id not in USER_DB:
            return False
        del USER_DB[user_id]
        return True

# Експортуємо інстанс класу для використання в роутерах
crud_user = CRUDUser()
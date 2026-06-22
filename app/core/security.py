from passlib.context import CryptContext
from passlib.exc import UnknownHashError
import hashlib
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

from jose import JWTError, jwt

from app.core.config import settings

# Змінюємо схему на стабільну sha256_crypt, яка не має конфліктів версій
pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Залишаємо твою нормалізацію
    pre = hashlib.sha256(plain_password.encode("utf-8")).hexdigest()
    try:
        return pwd_context.verify(pre, hashed_password)
    except UnknownHashError:
        return False


def get_password_hash(password: str) -> str:
    # Залишаємо твою нормалізацію
    pre = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return pwd_context.hash(pre)


def create_access_token(data: Dict[str, Any], expires_minutes: Optional[int] = None) -> str:
    to_encode = data.copy()
    expire_minutes = expires_minutes if expires_minutes is not None else settings.access_token_expire_minutes
    expire = datetime.utcnow() + timedelta(minutes=expire_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def decode_access_token(token: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload
    except JWTError as e:
        raise e

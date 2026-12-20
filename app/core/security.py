from datetime import datetime, timedelta, timezone
from typing import Any

import bcrypt
import jwt

from app.core.config import settings

def hash_password(plain_password: str) -> str:
    """将明文密码用 bcrypt 加盐哈希。"""
    salt = bcrypt.gensalt(plain_password)
    return bcrypt.hashpw(plain_password.encode("utf-8"), salt).decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """校验明文密码与数据库中的哈希值是否匹配。"""
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )

def create_access_token(subject: str | int, expires_minutes: int | None = None) -> str:
    """签发 JWT Token，subject 通常传 user_id。"""
    expire_delta = timedelta(minutes=expires_minutes or settings.JWT_EXPIRE_MINUTES)
    expire_at=datetime.now(timezone.utc) + expire_delta
    payload: dict[str, Any] = {
        "sub": str(subject),
        "exp": expire_at,
    }
    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )

def decode_access_token(token: str) -> dict[str, Any]:
    """解析并校验 JWT Token；过期或签名无效时会抛出 jwt.PyJWTError。"""
    return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_password, verify_password
from app.crud import user as user_crud
from app.models.user import User
from app.schemas.user import Token, UserLogin, UserRegister


def register_user(db: Session, data: UserRegister) -> User:
    """用户注册：校验唯一性 -> 加密密码 -> 落库。"""
    if user_crud.get_user_by_username(db, data.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已被占用",
        )
    if user_crud.get_user_by_email(db, data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="邮箱已被注册",
        )

    hashed_pw = hash_password(data.password)
    return user_crud.create_user(
        db=db,
        username=data.username,
        email=data.email,
        password_hash=hashed_pw,
    )


def login_user(db: Session, data: UserLogin) -> Token:
    """用户登录：校验账号密码 -> 检查状态 -> 签发 JWT。"""
    user = user_crud.get_user_by_username(db, data.username)
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账号已被禁用",
        )

    access_token = create_access_token(subject=user.id)
    return Token(access_token=access_token)
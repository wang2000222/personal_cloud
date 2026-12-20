from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user import Token, UserLogin, UserOut, UserRegister
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["用户认证"])


@router.post(
    "/register",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED,
    summary="用户注册",
)
def register(payload: UserRegister, db: Session = Depends(get_db)):
    """注册新用户，返回脱敏后的用户信息。"""
    return auth_service.register_user(db, payload)


@router.post(
    "/login",
    response_model=Token,
    summary="用户登录",
)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    """校验用户名与密码，返回 JWT access_token。"""
    return auth_service.login_user(db, payload)
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRegister(BaseModel):
    """用户注册入参。"""

    username: str = Field(..., min_length=3, max_length=64, description="用户名（3~64位）")
    email: EmailStr = Field(..., description="邮箱")
    password: str = Field(..., min_length=6, max_length=64, description="明文密码（6~64位）")


class UserLogin(BaseModel):
    """用户登录入参。"""

    username: str = Field(..., min_length=1, max_length=64, description="用户名")
    password: str = Field(..., min_length=1, max_length=64, description="密码")


class UserOut(BaseModel):
    """对外返回的用户信息（已脱敏，不含 password_hash）。"""

    id: int
    username: str
    email: EmailStr
    storage_quota: int
    storage_used: int
    is_active: bool
    created_at: datetime

    # 允许直接从 SQLAlchemy ORM 对象（User 实例）转换，等价于旧版的 orm_mode = True
    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    """登录成功返回的 JWT 凭证。"""

    access_token: str
    token_type: str = "bearer"
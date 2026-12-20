from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

class User(Base):
    """用户表 ORM 模型，对应数据库中的 users 表。"""
    __tablename__ = "user"
    id:Mapped[int] = mapped_column(
        BigInteger, primary_key=True,comment="用户表主键"
    )

    username:Mapped[str] = mapped_column(
        String(64),unique=True,nullable=False,index=True,comment="用户名"
    )

    email:Mapped[str] = mapped_column(
        String(128),unique=True,nullable=False,index=True ,comment="邮箱"
    )

    password_hash: Mapped[str] = mapped_column(
        String(255), nullable=False, comment="bcrypt 加密后的密码"
    )

    storage_quota: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=10 * 1024 * 1024 * 1024,  # 默认 10GB
        comment="总配额(字节)",
    )
    storage_used: Mapped[int] = mapped_column(
        BigInteger, nullable=False, default=0, comment="已用空间(字节)"
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True, comment="账号状态：True正常 False禁用"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now(), comment="创建时间"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="更新时间",
    )
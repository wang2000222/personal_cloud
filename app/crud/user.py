from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """按主键 ID 查询用户。"""
    return db.get(User, user_id)


def get_user_by_username(db: Session, username: str) -> User | None:
    """按用户名查询用户。"""
    stmt = select(User).where(User.username == username)
    return db.scalar(stmt)


def get_user_by_email(db: Session, email: str) -> User | None:
    """按邮箱查询用户。"""
    stmt = select(User).where(User.email == email)
    return db.scalar(stmt)


def create_user(
    db: Session,
    username: str,
    email: str,
    password_hash: str,
) -> User:
    """写入新用户并返回落库后的 ORM 对象。"""
    user = User(
        username=username,
        email=email,
        password_hash=password_hash,
    )
    db.add(user)
    db.commit()
    db.refresh(user)  # 刷新以获取数据库生成的 id 和 created_at
    return user
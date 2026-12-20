from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from app.core.config import settings

# 创建引擎（自带连接池，类似 Java 的 DataSource）
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    echo=True,  # 开发期打印 SQL，上线改为 False
)
# 会话工厂（类似 SqlSessionFactory）
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ORM 模型基类
Base = declarative_base()

def get_db() -> Generator[Session, None, None]:
    """FastAPI 依赖注入：为每个请求分配独立 Session，请求结束后自动关闭。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
# 简单测试连通性
if __name__ == "__main__":
    with engine.connect() as conn:
        print("数据库连接成功:", conn.execute(text("SELECT 1")).scalar())
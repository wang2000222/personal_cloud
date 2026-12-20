from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# 定位到项目根目录的 .env（假设当前文件在 app/core/config.py，按实际层级调整 parents 下标）
BASE_DIR = Path(__file__).resolve().parents[2]


# 对标 Spring Boot 的 @ConfigurationProperties
class Settings(BaseSettings):
    """应用全局配置，自动从项目根目录的 .env 文件读取。"""

    DATABASE_URL: str
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440  # 默认 24 小时

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """单例缓存配置对象，避免每次调用重复读取磁盘文件。"""
    return Settings()


# 直接导入使用：from app.core.config import settings
settings = get_settings()
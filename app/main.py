from fastapi import FastAPI

from app.api.v1 import auth

app = FastAPI(
    title="个人网盘后端系统",
    version="0.1.0",
    description="基于 FastAPI + SQLAlchemy 2.0 + MinIO 的个人云存储服务",
)

# 挂载 v1 路由，最终接口路径为 /api/v1/auth/register 和 /api/v1/auth/login
app.include_router(auth.router, prefix="/api/v1")


@app.get("/health", tags=["系统检查"])
def health_check():
    """健康检查接口。"""
    return {"status": "ok"}
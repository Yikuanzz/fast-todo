from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api import api_router
from app.db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行：初始化数据库
    init_db()
    yield
    # 关闭时执行：清理资源（如果需要的话）
    # 目前不需要清理操作


# 创建 FastAPI 应用实例
app = FastAPI(
    title="TodoList API",
    description="一个简单的 TodoList API 示例",
    version="1.0.0",
    lifespan=lifespan
)

# 包含 API 路由
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    """根路径"""
    return {
        "message": "欢迎使用 TodoList API!",
        "docs": "/docs",
        "api": "/api/v1"
    }

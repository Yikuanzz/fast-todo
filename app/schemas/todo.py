from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class TodoBase(SQLModel):
    """Todo 基础 Schema"""
    title: str = Field(..., min_length=1, max_length=200, description="Todo 标题")
    description: Optional[str] = Field(default=None, max_length=1000, description="Todo 描述")
    completed: bool = Field(default=False, description="是否完成")


class TodoCreate(TodoBase):
    """创建 Todo 的 Schema"""
    pass


class TodoUpdate(SQLModel):
    """更新 Todo 的 Schema"""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: Optional[bool] = None


class TodoResponse(TodoBase):
    """Todo 响应 Schema"""
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


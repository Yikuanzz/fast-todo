from sqlmodel import Field, SQLModel, Column, DateTime
from sqlalchemy import func
from datetime import datetime
from typing import Optional


class Todo(SQLModel, table=True):
    """Todo 数据模型"""
    __tablename__ = "todos"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(..., min_length=1, max_length=200, index=True, description="Todo 标题")
    description: Optional[str] = Field(default=None, max_length=1000, description="Todo 描述")
    completed: bool = Field(default=False, description="是否完成")
    created_at: Optional[datetime] = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
        default=None,
        description="创建时间"
    )
    updated_at: Optional[datetime] = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now()),
        default=None,
        description="更新时间"
    )


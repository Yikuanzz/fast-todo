from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List, Optional
from app.db.database import get_db
from app.repo.todo import TodoRepository
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("/", response_model=List[TodoResponse])
def get_todos(
    skip: int = Query(0, ge=0, description="跳过条数"),
    limit: int = Query(100, ge=1, le=1000, description="返回条数"),
    completed: Optional[bool] = Query(None, description="筛选完成状态"),
    db: Session = Depends(get_db)
):
    """获取 Todo 列表"""
    todos = TodoRepository.get_todos(db, skip=skip, limit=limit, completed=completed)
    return todos


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    """根据 ID 获取单个 Todo"""
    todo = TodoRepository.get_todo(db, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    return todo


@router.post("/", response_model=TodoResponse, status_code=201)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    """创建新的 Todo"""
    return TodoRepository.create_todo(db, todo)


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    """更新 Todo"""
    todo = TodoRepository.update_todo(db, todo_id, todo_update)
    if not todo:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    return todo


@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """删除 Todo"""
    success = TodoRepository.delete_todo(db, todo_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    return None


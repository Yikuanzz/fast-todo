from sqlmodel import Session, select
from typing import List, Optional
from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate


class TodoRepository:
    """Todo 数据访问层"""

    @staticmethod
    def get_todo(db: Session, todo_id: int) -> Optional[Todo]:
        """根据 ID 获取单个 Todo"""
        return db.get(Todo, todo_id)

    @staticmethod
    def get_todos(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        completed: Optional[bool] = None
    ) -> List[Todo]:
        """获取 Todo 列表"""
        statement = select(Todo)
        if completed is not None:
            statement = statement.where(Todo.completed == completed)
        statement = statement.offset(skip).limit(limit)
        return list(db.exec(statement))

    @staticmethod
    def create_todo(db: Session, todo: TodoCreate) -> Todo:
        """创建新的 Todo"""
        db_todo = Todo.model_validate(todo)
        db.add(db_todo)
        db.commit()
        db.refresh(db_todo)
        return db_todo

    @staticmethod
    def update_todo(db: Session, todo_id: int, todo_update: TodoUpdate) -> Optional[Todo]:
        """更新 Todo"""
        db_todo = db.get(Todo, todo_id)
        if not db_todo:
            return None

        update_data = todo_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_todo, field, value)

        db.add(db_todo)
        db.commit()
        db.refresh(db_todo)
        return db_todo

    @staticmethod
    def delete_todo(db: Session, todo_id: int) -> bool:
        """删除 Todo"""
        db_todo = db.get(Todo, todo_id)
        if not db_todo:
            return False

        db.delete(db_todo)
        db.commit()
        return True


from fastapi import APIRouter
from app.api import todo

api_router = APIRouter()
api_router.include_router(todo.router)

__all__ = ["api_router"]


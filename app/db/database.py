from sqlmodel import create_engine, Session, SQLModel
from app.models.todo import Todo  # 导入所有模型以注册表

# SQLite 数据库配置（可以根据需要改为 PostgreSQL、MySQL 等）
DATABASE_URL = "sqlite:///./todo.db"

# 创建数据库引擎
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # SQLite 需要这个参数
    echo=True  # 打印 SQL 语句（开发时有用）
)


def get_db():
    """数据库依赖注入"""
    with Session(engine) as session:
        yield session


def init_db():
    """初始化数据库表"""
    SQLModel.metadata.create_all(engine)


# TodoList API

一个基于 FastAPI 的 TodoList 示例应用。

## 功能特性

- ✅ 创建、读取、更新、删除 Todo 项
- ✅ 按完成状态筛选 Todo
- ✅ 分页查询支持
- ✅ 自动生成的 API 文档
- ✅ SQLite 数据库（可轻松切换为其他数据库）
- ✅ 使用 SQLModel（结合 SQLAlchemy 和 Pydantic 的优势）

## 项目结构

```
todo/
├── app/
│   ├── api/           # API 路由
│   │   ├── todo.py    # Todo 相关路由
│   │   └── __init__.py
│   ├── db/            # 数据库配置
│   │   ├── base.py    # SQLModel Base
│   │   ├── database.py # 数据库连接
│   │   └── __init__.py
│   ├── models/        # 数据库模型（SQLModel table=True）
│   │   ├── todo.py    # Todo 模型
│   │   └── __init__.py
│   ├── schemas/       # SQLModel Schemas（用于 API）
│   │   ├── todo.py    # Todo Schemas
│   │   └── __init__.py
│   ├── repo/          # 数据访问层
│   │   ├── todo.py    # Todo Repository
│   │   └── __init__.py
│   ├── utils/         # 工具函数
│   ├── main.py        # FastAPI 应用入口
│   └── __init__.py
├── main.py            # 应用启动文件
├── pyproject.toml     # 项目配置
└── README.md
```

## 安装依赖

```bash
pip install -e .
```

或者使用 pip 直接安装：

```bash
pip install fastapi uvicorn sqlmodel
```

注意：SQLModel 会自动安装 SQLAlchemy 和 Pydantic 作为依赖。

## 运行应用

```bash
python main.py
```

应用将在 `http://localhost:8000` 启动。

## API 文档

启动应用后，访问以下地址查看交互式 API 文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 端点

### 获取所有 Todo
```
GET /api/v1/todos
```

查询参数：
- `skip`: 跳过条数（默认: 0）
- `limit`: 返回条数（默认: 100，最大: 1000）
- `completed`: 筛选完成状态（可选: true/false）

### 获取单个 Todo
```
GET /api/v1/todos/{todo_id}
```

### 创建 Todo
```
POST /api/v1/todos
```

请求体：
```json
{
  "title": "学习 FastAPI",
  "description": "完成一个 TodoList 示例",
  "completed": false
}
```

### 更新 Todo
```
PUT /api/v1/todos/{todo_id}
```

请求体（所有字段可选）：
```json
{
  "title": "更新后的标题",
  "description": "更新后的描述",
  "completed": true
}
```

### 删除 Todo
```
DELETE /api/v1/todos/{todo_id}
```

## 示例请求

### 创建 Todo
```bash
curl -X POST "http://localhost:8000/api/v1/todos" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "完成 FastAPI 项目",
    "description": "学习并实践 FastAPI",
    "completed": false
  }'
```

### 获取所有 Todo
```bash
curl "http://localhost:8000/api/v1/todos"
```

### 获取未完成的 Todo
```bash
curl "http://localhost:8000/api/v1/todos?completed=false"
```

### 更新 Todo
```bash
curl -X PUT "http://localhost:8000/api/v1/todos/1" \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

### 删除 Todo
```bash
curl -X DELETE "http://localhost:8000/api/v1/todos/1"
```

## 数据库

默认使用 SQLite 数据库，数据库文件会保存在项目根目录下的 `todo.db`。

要切换到其他数据库（如 PostgreSQL），只需修改 `app/db/database.py` 中的 `DATABASE_URL`。

例如 PostgreSQL：
```python
DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

## 技术栈

- **FastAPI**: 现代、快速的 Web 框架
- **SQLModel**: 结合 SQLAlchemy 和 Pydantic 的优势，减少代码重复
- **SQLAlchemy**: 底层 ORM 框架（SQLModel 基于此）
- **Pydantic**: 底层数据验证（SQLModel 基于此）
- **Uvicorn**: ASGI 服务器

## SQLModel 的优势

SQLModel 由 FastAPI 的作者创建，它结合了 SQLAlchemy 和 Pydantic：

- ✨ **减少代码重复**：同一个模型既可以是数据库表模型，也可以是 API 响应模型
- ✨ **类型安全**：完整的类型提示支持，更好的 IDE 自动补全
- ✨ **简单易用**：使用 Python 类型注解即可定义模型
- ✨ **完全兼容**：与 FastAPI、SQLAlchemy 和 Pydantic 完全兼容

参考文档：https://sqlmodel.tiangolo.com/


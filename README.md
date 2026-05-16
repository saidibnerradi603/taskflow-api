# TaskFlow API

A lightweight task management REST API built with FastAPI.

---

## Features

- Create, read, update, and delete tasks
- Search tasks by title or status
- Filter tasks by completion status
- Automatic timestamps for created and updated dates

---

## Tech Stack

- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Validation**: Pydantic v2

---

## API Endpoints

### Create Task

```http
POST /tasks
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "pending"
}
```

**Response** (`201 Created`):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "pending",
  "created_at": "2026-05-16T10:00:00Z"
}
```

---

### Get All Tasks

```http
GET /tasks
```

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `status` | string | Filter by status: `pending`, `in_progress`, `done` |

**Response** (`200 OK`):
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "status": "pending",
    "created_at": "2026-05-16T10:00:00Z"
  }
]
```

---

### Get Task by ID

```http
GET /tasks/{task_id}
```

**Response** (`200 OK`):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "pending",
  "created_at": "2026-05-16T10:00:00Z"
}
```

**Error** (`404 Not Found`):
```json
{
  "detail": "Task not found"
}
```

---

### Update Task

```http
PUT /tasks/{task_id}
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Updated list: milk, eggs, bread, butter",
  "status": "in_progress"
}
```

**Response** (`200 OK`):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Updated list: milk, eggs, bread, butter",
  "status": "in_progress",
  "created_at": "2026-05-16T10:00:00Z"
}
```

---

### Delete Task

```http
DELETE /tasks/{task_id}
```

**Response** (`200 OK`):
```json
{
  "message": "Task deleted successfully",
  "deletedTaskId": 1
}
```

---

### Search Tasks

```http
GET /tasks/search
```

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `title` | string | Search by title (partial match) |
| `status` | string | Filter by status |

**Response** (`200 OK`):
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "status": "pending"
  }
]
```

---

## Data Model

### Task Schema

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `title` | string | Yes | Task title (1-100 characters) |
| `description` | string | No | Task description |
| `status` | string | No | One of: `pending`, `in_progress`, `done`. Default: `pending` |

---

## Setup

```bash
pip install fastapi uvicorn
python main.py
```

Server runs at `http://localhost:8000`

API docs available at `http://localhost:8000/docs`

---

## License

MIT

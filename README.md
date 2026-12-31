# Task Manager API

A REST API for managing projects and tasks, with JWT authentication and role-based access control. Built with FastAPI and PostgreSQL.

## Features

- Registration and login with JWT tokens and bcrypt password hashing
- Roles: manager, team lead and member
- Managers create, update and delete projects
- Deleting a project also deletes its tasks
- Members create tasks and track status: `TODO`, `IN_PROGRESS`, `DONE`
- A task can be changed only by its creator, a team lead or a manager
- View, update and delete your own account

## Tech stack

Python, FastAPI, SQLAlchemy, PostgreSQL, Pydantic

## Project structure

```
app/
  api/        routes and auth dependencies
  services/   business logic
  model/      database models
  schema/     request and response schemas
  core/       settings, security, logging
  db/         database session
```

## Setup

You need Python 3.10–3.13 and a running PostgreSQL server.

```bash
git clone https://github.com/aish22k/task-manager-api.git
cd task-manager-api
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
```

Create a database, copy `.env.example` to `.env`, fill in your values and run:

```bash
uvicorn app.main:app --reload
```

Tables are created on startup. Interactive docs: http://127.0.0.1:8000/docs

New users are members. To make someone a manager:

```sql
UPDATE users SET role = 'maneger' WHERE email = 'you@example.com';
```

For a team lead, use `'teamLead'` (capital L).

## API endpoints

| Method | Path | Access |
|---|---|---|
| POST | `/auth/Register` | Public |
| POST | `/auth/login` | Public |
| GET | `/users/me` | Logged in |
| PUT | `/users/update` | Logged in |
| DELETE | `/users/delete` | Logged in |
| GET | `/projects/projects` | Logged in |
| POST | `/projects/createproject` | Manager |
| POST | `/projects/updateproject/{project_id}` | Manager |
| DELETE | `/projects/deleteproject/{project_id}` | Manager |
| GET | `/task/project/{project_id}` | Logged in |
| POST | `/task/project/{project_id}` | Logged in |
| PUT | `/task/{task_id}` | Creator, team lead or manager |
| DELETE | `/task/{task_id}` | Creator, team lead or manager |

Send `Authorization: Bearer <token>` with protected requests.

## Planned improvements

- Project member management
- Automated tests and pagination

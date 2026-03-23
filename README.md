## Setup

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

## Run tests

```bash
uv run pytest
```

## API

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/auth/register/` | Register, returns token |
| POST | `/api/auth/login/` | Login, returns token |
| GET/POST | `/api/tasks/` | List / create tasks |
| GET/PUT/PATCH/DELETE | `/api/tasks/<id>/` | Task detail |
| POST | `/api/tasks/<id>/complete/` | Mark task done |
| GET/POST | `/api/tasks/<id>/comments/` | List / add comments |
| DELETE | `/api/tasks/<id>/comments/<id>/` | Delete comment |
| GET | `/api/users/` | List users |

Task fields: `title`, `description`, `status` (`todo`/`in_progress`/`done`), `assignee` (user id).

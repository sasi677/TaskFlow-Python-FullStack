# TaskFlow — Full-Stack Task Management System

TaskFlow is a responsive task and project management web application built with **Python, Django, Django REST Framework, HTML, CSS and JavaScript**. Users can organise workspaces, manage project tasks, set priorities and deadlines, and monitor progress from a dashboard.

## Features

- Secure Django session authentication and user-specific data access
- Dashboard with total, completed, in-progress and to-do task metrics
- Project CRUD: create, view and delete projects
- Task CRUD: create, edit, delete and update task status
- Task priority, status and due-date tracking
- Search tasks by title, description or project; filter by status
- Responsive interface for desktop and mobile
- REST API endpoints for projects and tasks, protected by session authentication
- Django admin interface

## Tech stack

- Backend: Python 3.11+, Django 5.x
- API: Django REST Framework
- Frontend: Django Templates, HTML5, CSS3, JavaScript
- Database: SQLite for local development; PostgreSQL supported through `DATABASE_URL`
- Deployment: Render + Gunicorn + WhiteNoise

## Run locally

1. Clone the repository and enter the folder:

   ```bash
   git clone https://github.com/YOUR_USERNAME/taskflow.git
   cd taskflow
   ```

2. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies and prepare the database:

   ```bash
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Start the development server:

   ```bash
   python manage.py runserver
   ```

5. Open `http://127.0.0.1:8000/` and sign in with the superuser account.

## API endpoints

All API endpoints require an authenticated session.

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/projects/` | List or create your projects |
| GET, PUT, PATCH, DELETE | `/api/projects/{id}/` | Retrieve, update or delete a project |
| GET, POST | `/api/tasks/` | List or create tasks |
| GET, PUT, PATCH, DELETE | `/api/tasks/{id}/` | Retrieve, update or delete a task |

The browsable API is available at `/api/` after login.

## Deploy on Render

1. Push this repository to GitHub.
2. Create a new **Web Service** on Render and connect the repository.
3. Set the build command to `./build.sh`.
4. Set the start command to `gunicorn taskflow.wsgi:application`.
5. Add environment variables:
   - `SECRET_KEY`: a long, unique random secret
   - `DEBUG`: `False`
   - `ALLOWED_HOSTS`: your Render hostname, e.g. `taskflow.onrender.com`
   - `DATABASE_URL`: the internal connection URL of your Render PostgreSQL database (recommended for persistent production data)
6. Deploy. The build script collects static files and applies migrations.

**Important:** Do not deploy with the development `SECRET_KEY`. Use a persistent PostgreSQL database for production; local SQLite files may not persist on ephemeral hosting.

## Project structure

```text
taskflow/
├── core/
│   ├── migrations/
│   ├── static/core/css/style.css
│   ├── static/core/js/app.js
│   ├── templates/core/
│   ├── admin.py
│   ├── api.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── taskflow/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .gitignore
├── build.sh
├── manage.py
└── requirements.txt
```

## Skills demonstrated

Python OOP and Django architecture, relational data modelling, authentication and authorisation, CRUD operations, REST API design, ORM queries, form validation, responsive UI development, Git/GitHub workflow, environment-based configuration and cloud deployment.

## Future improvements

- Team collaboration and task assignment
- Email reminders for upcoming deadlines
- Drag-and-drop Kanban board
- Automated tests and CI with GitHub Actions
- JWT authentication for a separate frontend client

---

Built as a portfolio project to demonstrate end-to-end Python full-stack development.

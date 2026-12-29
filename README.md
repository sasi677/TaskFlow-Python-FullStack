# TaskFlow – Full-Stack Task Management System

TaskFlow is a full-stack task and project management web application developed using Python and Django. It helps users organize projects, manage tasks, track deadlines, set priorities, and monitor productivity through an interactive dashboard.

## Features

- User registration, login, and authentication
- Personalized dashboard with task statistics
- Create, view, and manage projects
- Create, edit, and delete tasks
- Task priority and status management
- Due-date tracking
- Search tasks by title, description, or project
- Filter tasks by status
- Responsive user interface for desktop and mobile
- REST API using Django REST Framework
- Django administration panel

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| REST API | Django REST Framework |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite / PostgreSQL |
| Deployment | Render |
| Version Control | Git and GitHub |

## Project Structure

```text
TaskFlow-Python-FullStack/
│
├── core/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── api.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── taskflow/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── build.sh
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sasi677/TaskFlow-Python-FullStack.git
cd TaskFlow-Python-FullStack
```

### 2. Create a virtual environment

**Windows:**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser:

- Application: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/projects/` | List and create projects |
| GET, PUT, PATCH, DELETE | `/api/projects/{id}/` | Manage individual projects |
| GET, POST | `/api/tasks/` | List and create tasks |
| GET, PUT, PATCH, DELETE | `/api/tasks/{id}/` | Manage individual tasks |

API access requires an authenticated session.

## Deployment

The project is configured for deployment using Render, Gunicorn, and WhiteNoise.

Production configuration includes environment-based settings and PostgreSQL support through `DATABASE_URL`.

## Skills Demonstrated

- Python programming
- Django web development
- Django ORM and database management
- User authentication and authorization
- REST API development
- CRUD operations
- Frontend development
- Git and GitHub
- Application deployment

## Future Enhancements

- Team collaboration and task assignment
- Email notifications and deadline reminders
- Drag-and-drop Kanban board
- Automated testing
- GitHub Actions CI/CD integration

---

**Developer:** Sowmya Katikam

**GitHub Repository:** https://github.com/sasi677/TaskFlow-Python-FullStack

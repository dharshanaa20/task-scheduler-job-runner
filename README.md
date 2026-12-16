# Task Scheduler & Job Runner

A web-based Task Scheduler and Job Runner developed as part of the Python Internship Online Free program at Data Alcott Systems.

The application allows users to create, manage, schedule, execute, and monitor background jobs through a Django web interface.

## 1. Project Overview

The Task Scheduler & Job Runner is designed to automate and manage scheduled tasks efficiently. It provides a centralized dashboard to manage jobs, view execution logs, monitor performance, and configure schedules.

**Internship Details:**
- **Internship:** Python Internship Online Free
- **Company:** Data Alcott Systems
- **Task Name:** Task Scheduler & Job Runner
- **Task ID:** PY-AT-002
- **Student Code:** DAS-AT-002

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| MySQL 8 | Database management |
| Celery | Background task execution |
| Redis / Memurai | Message broker |
| Django Celery Beat | Periodic task scheduling |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| Bootstrap 5 | UI components |
| Chart.js | Monitoring charts |

## 3. Project Features

### 3.1 Dashboard
- Displays job statistics.
- Shows recent jobs and execution logs.
- Provides quick navigation to project modules.

### 3.2 Job Management
- Create new jobs.
- View job details.
- Edit existing jobs.
- Delete jobs.
- Search and filter jobs.

### 3.3 Job Scheduling
- Manage scheduled jobs.
- Configure job execution schedules.
- View available schedules.

### 3.4 Background Job Execution
- Uses Celery for background task execution.
- Supports predefined task handlers.
- Records job execution results.

### 3.5 Job Logs
- Displays job execution history.
- Shows execution status and log details.
- Supports filtering and pagination.

### 3.6 Monitoring
- Displays job execution metrics.
- Provides monitoring charts.
- Shows execution statistics.

### 3.7 Notifications
- Includes email notification functionality.
- Includes webhook notification functionality.
- Supports notification configuration.

### 3.8 Retry and Job Dependencies
- Supports retry handling for failed tasks.
- Checks job dependencies before execution.
- Prevents dependent jobs from running before their prerequisites are completed.

## 4. Project Structure

```text
task_scheduler/
│
├── scheduler/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   └── celery.py
│
├── jobs/
│   ├── migrations/
│   ├── static/
│   │   └── jobs/
│   │       └── style.css
│   │
│   ├── templates/
│   │   └── jobs/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── job_list.html
│   │       ├── job_detail.html
│   │       ├── job_form.html
│   │       ├── job_confirm_delete.html
│   │       ├── job_logs.html
│   │       ├── schedule_list.html
│   │       └── monitoring.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tasks.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── submission/
│   ├── scheduler_db_backup_sanitized.sql
│   └── screenshots/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Database Design

The project uses MySQL 8 as its database.

The application includes the following models:

1. **JobCategory** – Stores job categories.
2. **Job** – Stores job information.
3. **JobLog** – Stores job execution logs.
4. **JobSchedule** – Stores scheduling information.
5. **JobDependency** – Manages dependencies between jobs.
6. **JobNotification** – Stores notification details.
7. **JobMetric** – Stores job execution metrics.

Django migrations are used to manage database schema changes.

## 6. User Interface

The application uses a Royal Burgundy theme.

**Color Palette:**

| Element | Color |
|---|---|
| Primary | `#9F1239` |
| Secondary | `#BE123C` |
| Sidebar | `#4C0519` |
| Background | `#FFF1F2` |
| Cards | `#FFFFFF` |
| Accent | `#FB7185` |
| Hover | `#881337` |

The interface includes a responsive sidebar, dashboard cards, tables, forms, and monitoring charts.

## 7. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/dharshanaa20/task-scheduler-job-runner.git
```

### Step 2: Navigate to the Project Folder

```bash
cd task-scheduler-job-runner
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Local Secrets

Create a `local_secrets.json` file in the project root containing your own Django secret key and MySQL database password.

Do not upload this file to GitHub.

### Step 7: Configure MySQL

Create a MySQL database and configure the database connection in your local settings.

### Step 8: Apply Migrations

```bash
python manage.py migrate
```

### Step 9: Create a Superuser

```bash
python manage.py createsuperuser
```

### Step 10: Start the Django Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

## 8. Running Background Services

The application uses Celery and Memurai as its background task infrastructure.

Make sure the Redis-compatible Memurai service is running.

Start the Celery worker in a separate terminal:

```bash
celery -A scheduler worker -l info --pool=solo
```

Start Celery Beat in another terminal:

```bash
celery -A scheduler beat -l info
```

## 9. Testing

Automated tests are included in the `jobs/tests.py` file.

Run the tests using:

```bash
python manage.py test
```

Check the Django project configuration:

```bash
python manage.py check
```

Check whether new migrations are required:

```bash
python manage.py makemigrations --check --dry-run
```

## 10. Database Backup

A sanitized, schema-only MySQL database backup is included in the submission folder.

**File:**

```text
submission/scheduler_db_backup_sanitized.sql
```

This backup contains database table structures without application records.

The original database backup containing private records is excluded from the public repository.

## 11. Security

- Local secrets are stored separately from the source code.
- Sensitive configuration files are excluded using `.gitignore`.
- The original database backup is excluded from GitHub.
- Background tasks use predefined task handlers rather than arbitrary shell command execution.

## 12. Internship Task Link

**Task Reference:**

https://www.freeinternships.in/blog/

**GitHub Repository:**

https://github.com/dharshanaa20/task-scheduler-job-runner

## 13. Learning Outcomes

Through this project, I gained practical experience in:

- Python and Django application development.
- MySQL database integration.
- Django models, views, forms, and templates.
- Background task execution using Celery.
- Periodic task scheduling.
- Job monitoring and execution logging.
- Retry handling and job dependencies.
- Building responsive web interfaces.
- Writing automated tests.
- Git and GitHub project management.

## 14. Project Status

The core application development and testing activities have been completed.

Remaining internship submission activities include preparing screenshots, the project report, the demonstration video, deployment, and the final blog submission.

---

**Developed as part of the Python Internship Online Free program.**

**Data Alcott Systems**
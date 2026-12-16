# Task Scheduler & Job Runner

**Internship:** Python Internship Online Free
**Company:** Data Alcott Systems
**Task ID:** PY-AT-002
**Student Code:** DAS-AT-002

## 1. Project Overview

Task Scheduler & Job Runner is a Django-based web application for creating, scheduling, executing, and monitoring background jobs.

It provides job management, recurring schedules, execution logs, performance monitoring, email and webhook notifications, automatic retries, and job dependency checking.

## 2. Technology Stack

- Python 3.14
- Django 6.0.11
- MySQL 8
- Django ORM
- Celery 5.7
- Memurai (Redis-compatible broker)
- Django Celery Beat
- Bootstrap 5
- HTML5 and CSS3
- JavaScript
- Chart.js

**Note:** The application was developed and tested with the versions listed above. The internship assignment specifies Django 4.x as its target stack.

## 3. Main Features

### Job Management
- Create, view, update, and delete jobs.
- Organize jobs into categories.
- Configure job frequency and status.
- Search and filter jobs.

### Job Scheduling
- One-time and recurring schedules.
- Hourly, daily, weekly, and monthly frequencies.
- Cron-based scheduling support.
- Background execution using Celery.

### Logging and Monitoring
- Job execution logs.
- Success and failure tracking.
- Execution duration tracking.
- Dashboard statistics.
- Performance metrics.
- Monitoring charts.

### Notifications
- Email notifications using Django's email framework.
- Webhook notifications.
- Completion and failure notifications.

### Retry and Dependencies
- Automatic retries after job failure.
- Configurable maximum retry attempts.
- Job dependency checking.

### User Interface
- Responsive dashboard.
- Job listing and filtering.
- Job details and forms.
- Schedule management page.
- Execution log viewer.
- Monitoring page.
- Royal Burgundy theme.

## 4. Project Structure

```text
task_scheduler/
|
|-- scheduler/
|   |-- settings.py
|   |-- urls.py
|   |-- celery.py
|   |-- wsgi.py
|
|-- jobs/
|   |-- migrations/
|   |-- static/jobs/
|   |-- templates/jobs/
|   |-- admin.py
|   |-- forms.py
|   |-- models.py
|   |-- tasks.py
|   |-- tests.py
|   |-- urls.py
|   |-- views.py
|
|-- manage.py
|-- README.md
|-- requirements.txt

## 5. Project Links

- **GitHub Repository:** https://github.com/dharshanaa20/task-scheduler-job-runner
- **Internship Task Link:** https://www.freeinternships.in/blog/

## 6. Database Backup

A sanitized, schema-only MySQL backup is included:

`submission/scheduler_db_backup_sanitized.sql`

It contains database table structures without personal records.

## 7. Testing

The project includes automated Django tests for:
- Job category creation.
- Job creation.
- Job string representation.

Run tests using: `py manage.py test`

## 8. Internship Submission

- Task ID: PY-AT-002
- Student Code: DAS-AT-002
- Company: Data Alcott Systems

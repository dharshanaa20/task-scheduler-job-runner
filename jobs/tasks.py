import json
from datetime import timedelta
from urllib.request import Request, urlopen
from urllib.parse import urlparse

from celery import shared_task
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import F

from croniter import croniter

from .models import (
    Job,
    JobLog,
    JobMetric,
    JobSchedule,
    JobNotification,
    JobDependency,

)
def send_job_notifications(job, status, message):
    """
    Send active email and webhook notifications for a job.
    Notification failures will not interrupt job execution.
    """

    notifications = JobNotification.objects.filter(
        job=job,
        is_active=True
    )

    for notification in notifications:

        try:

            if notification.notification_type == 'email':

                send_mail(
                    subject=f"Task Scheduler: {job.name} - {status}",
                    message=message,
                    from_email=getattr(
                        settings,
                        'DEFAULT_FROM_EMAIL',
                        None
                    ),
                    recipient_list=[notification.recipient],
                    fail_silently=False,
                )

            elif notification.notification_type == 'webhook':

                parsed_url = urlparse(notification.recipient)

                if parsed_url.scheme not in ('http', 'https'):
                    raise ValueError("Webhook URL must use HTTP or HTTPS.")

                payload = {
                    'job_id': job.id,
                    'job_name': job.name,
                    'status': status,
                    'message': message,
                    'timestamp': timezone.now().isoformat(),
                }

                request = Request(
                    notification.recipient,
                    data=json.dumps(payload).encode('utf-8'),
                    headers={
                        'Content-Type': 'application/json'
                    },
                    method='POST'
                )

                with urlopen(request, timeout=10) as response:
                    response.read()

        except Exception as exc:

            print(
                f"Notification failed for job {job.id}: {exc}"
            )
def system_health_check(job):
    """Run a basic application and database health check."""
    from django.db import connection

    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        cursor.fetchone()

    return "System health check completed successfully. Database connection is working."


def generate_report(job):
    """Generate a basic report about the scheduler."""
    total_jobs = Job.objects.count()
    completed_jobs = Job.objects.filter(status='completed').count()
    failed_jobs = Job.objects.filter(status='failed').count()

    return (
        "Scheduler Report Generated\n"
        f"Total jobs: {total_jobs}\n"
        f"Completed jobs: {completed_jobs}\n"
        f"Failed jobs: {failed_jobs}"
    )



def backup_status(job):
    """Generate a backup status report without executing shell commands."""
    return (
        f"Backup task '{job.name}' executed successfully.\n"
        "This is a demonstration task; no database backup file was created."
    )


# Only these predefined task types are permitted.
ALLOWED_TASKS = {
    'system_health_check': system_health_check,
    'generate_report': generate_report,
    'backup_status': backup_status,
}

@shared_task(bind=True, name='jobs.tasks.execute_job')
def execute_job(self, job_id):
    """Execute an approved job, record results, retry failures and notify."""

    try:
        job = Job.objects.get(id=job_id)
    except Job.DoesNotExist:
        return f"Job {job_id} does not exist."

    if job.status in ['paused', 'cancelled']:
        return f"Job '{job.name}' was not executed because it is {job.status}."
    # Check whether prerequisite jobs have completed.
    dependencies = JobDependency.objects.filter(
        job=job
    ).select_related('depends_on')

    incomplete_dependencies = [
        dependency.depends_on.name
        for dependency in dependencies
        if dependency.depends_on.status != 'completed'
    ]

    if incomplete_dependencies:
        job.status = 'pending'
        job.save(update_fields=['status', 'updated_at'])

        return (
            f"Job '{job.name}' is waiting for these dependencies: "
            f"{', '.join(incomplete_dependencies)}"
        )
    handler = ALLOWED_TASKS.get(job.command.strip())

    if handler is None:
        return (
            f"Job '{job.name}' was not executed. "
            "Unsupported task type. Use an approved task type."
        )

    start_time = timezone.now()

    job.status = 'running'
    job.save(update_fields=['status', 'updated_at'])

    log = JobLog.objects.create(
        job=job,
        status='started',
        start_time=start_time
    )

    try:
        output = handler(job)

        end_time = timezone.now()
        duration = (end_time - start_time).total_seconds()

        log.status = 'completed'
        log.end_time = end_time
        log.duration = duration
        log.output = output
        log.save()

        job.status = 'completed'
        job.last_run = end_time
        job.retry_count = 0

        job.save(
            update_fields=[
                'status',
                'last_run',
                'retry_count',
                'updated_at'
            ]
        )

        metric, created = JobMetric.objects.get_or_create(job=job)

        new_total = metric.total_runs + 1

        metric.average_duration = (
            (metric.average_duration * metric.total_runs + duration)
            / new_total
        )

        metric.total_runs = new_total
        metric.successful_runs += 1
        metric.last_success = end_time
        metric.save()

        send_job_notifications(
            job,
            'completed',
            f"Job '{job.name}' completed successfully.\n\n{output}"
        )

        return output

    except Exception as exc:

        end_time = timezone.now()
        duration = (end_time - start_time).total_seconds()

        log.status = 'failed'
        log.end_time = end_time
        log.duration = duration
        log.error = str(exc)
        log.save()

        job.retry_count += 1
        job.last_run = end_time

        metric, created = JobMetric.objects.get_or_create(job=job)

        metric.total_runs += 1
        metric.failed_runs += 1
        metric.last_failure = end_time
        metric.save()

        if job.retry_count <= job.max_retries:

            job.status = 'pending'
            job.save(
                update_fields=[
                    'status',
                    'retry_count',
                    'last_run',
                    'updated_at'
                ]
            )

            raise self.retry(
                exc=exc,
                countdown=10,
                max_retries=job.max_retries
            )

        job.status = 'failed'

        job.save(
            update_fields=[
                'status',
                'retry_count',
                'last_run',
                'updated_at'
            ]
        )

        send_job_notifications(
            job,
            'failed',
            f"Job '{job.name}' failed after "
            f"{job.retry_count} failed attempt(s).\n\nError: {exc}"
        )

        return f"Job failed permanently: {str(exc)}"

@shared_task(name='jobs.tasks.dispatch_due_jobs')
def dispatch_due_jobs():
    """Find and dispatch jobs whose scheduled execution time has arrived."""

    now = timezone.now()
    dispatched = 0

    # Process one-time scheduled jobs.
    due_schedules = JobSchedule.objects.filter(
        scheduled_time__lte=now,
        is_executed=False,
        job__status__in=['pending', 'scheduled']
    ).select_related('job')

    for schedule in due_schedules:
        job = schedule.job

        schedule.is_executed = True
        schedule.executed_at = now
        schedule.save(update_fields=['is_executed', 'executed_at'])

        job.status = 'scheduled'
        job.save(update_fields=['status', 'updated_at'])

        execute_job.delay(job.id)
        dispatched += 1

    # Process recurring jobs.
    recurring_jobs = Job.objects.filter(
        frequency__in=['hourly', 'daily', 'weekly', 'monthly', 'cron'],
        next_run__lte=now
    ).exclude(status__in=['paused', 'cancelled', 'running'])

    for job in recurring_jobs:
        try:
            if job.frequency == 'hourly':
                next_time = job.next_run + timedelta(hours=1)

            elif job.frequency == 'daily':
                next_time = job.next_run + timedelta(days=1)

            elif job.frequency == 'weekly':
                next_time = job.next_run + timedelta(weeks=1)

            elif job.frequency == 'monthly':
                current = job.next_run
                month = current.month + 1
                year = current.year

                if month > 12:
                    month = 1
                    year += 1

                import calendar
                day = min(
                    current.day,
                    calendar.monthrange(year, month)[1]
                )

                next_time = current.replace(
                    year=year,
                    month=month,
                    day=day
                )

            elif job.frequency == 'cron':
                if not job.cron_expression.strip():
                    continue

                next_time = croniter(
                    job.cron_expression,
                    job.next_run
                ).get_next(type(job.next_run))

            else:
                continue

            # Advance the next run time before dispatching.
            job.next_run = next_time
            job.status = 'scheduled'
            job.save(update_fields=['next_run', 'status', 'updated_at'])

            execute_job.delay(job.id)
            dispatched += 1

        except Exception as exc:
            print(f"Scheduling error for job {job.id}: {exc}")

    return f"Dispatched {dispatched} job(s)."

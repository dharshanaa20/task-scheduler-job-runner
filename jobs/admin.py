from django.contrib import admin
from .models import (
    JobCategory,
    Job,
    JobLog,
    JobSchedule,
    JobDependency,
    JobNotification,
    JobMetric,
)


@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "color", "created_at")
    search_fields = ("name",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "status",
        "frequency",
        "created_by",
        "created_at",
    )
    list_filter = ("status", "frequency", "category")
    search_fields = ("name", "description")
    ordering = ("-created_at",)


@admin.register(JobLog)
class JobLogAdmin(admin.ModelAdmin):
    list_display = ("job", "status", "start_time", "end_time")
    list_filter = ("status",)
    search_fields = ("job__name",)


@admin.register(JobSchedule)
class JobScheduleAdmin(admin.ModelAdmin):
    list_display = ("job", "scheduled_time", "is_executed")
    list_filter = ("is_executed",)


@admin.register(JobDependency)
class JobDependencyAdmin(admin.ModelAdmin):
    list_display = ("job", "depends_on")


@admin.register(JobNotification)
class JobNotificationAdmin(admin.ModelAdmin):
    list_display = (
        "job",
        "notification_type",
        "recipient",
        "is_active",
    )
    list_filter = ("notification_type", "is_active")


@admin.register(JobMetric)
class JobMetricAdmin(admin.ModelAdmin):
    list_display = (
        "job",
        "total_runs",
        "successful_runs",
        "failed_runs",
        "average_duration",
    )
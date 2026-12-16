from django.urls import path
from . import views


urlpatterns = [

    # Dashboard
    path(
        '',
        views.DashboardView.as_view(),
        name='dashboard'
    ),

    # Job Management
    path(
        'jobs/',
        views.JobListView.as_view(),
        name='job_list'
    ),

    path(
        'jobs/create/',
        views.JobCreateView.as_view(),
        name='job_create'
    ),

    path(
        'jobs/<int:pk>/',
        views.JobDetailView.as_view(),
        name='job_detail'
    ),

    path(
        'jobs/<int:pk>/edit/',
        views.JobUpdateView.as_view(),
        name='job_edit'
    ),

    path(
        'jobs/<int:pk>/delete/',
        views.JobDeleteView.as_view(),
        name='job_delete'
    ),

    # Job Logs
    path(
        'logs/',
        views.JobLogListView.as_view(),
        name='job_logs'
    ),

    # Schedule
    path(
        'schedule/',
        views.ScheduleListView.as_view(),
        name='schedule_list'
    ),

    # Monitoring
    path(
        'monitoring/',
        views.MonitoringView.as_view(),
        name='monitoring'
    ),

]
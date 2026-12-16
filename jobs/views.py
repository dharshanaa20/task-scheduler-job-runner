import json

from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Sum, Avg

from .models import (
    Job,
    JobCategory,
    JobLog,
    JobMetric,
    JobSchedule,
)

from .forms import JobForm


# Dashboard View
class DashboardView(TemplateView):

    template_name = 'jobs/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['total_jobs'] = Job.objects.count()

        context['running_jobs'] = Job.objects.filter(
            status='running'
        ).count()

        context['completed_jobs'] = Job.objects.filter(
            status='completed'
        ).count()

        context['failed_jobs'] = Job.objects.filter(
            status='failed'
        ).count()

        context['pending_jobs'] = Job.objects.filter(
            status='pending'
        ).count()

        context['recent_jobs'] = Job.objects.select_related(
            'category'
        ).order_by('-created_at')[:5]

        context['total_executions'] = JobMetric.objects.aggregate(
            total=Sum('total_runs')
        )['total'] or 0

        context['successful_executions'] = JobMetric.objects.aggregate(
            total=Sum('successful_runs')
        )['total'] or 0

        context['failed_executions'] = JobMetric.objects.aggregate(
            total=Sum('failed_runs')
        )['total'] or 0

        context['average_duration'] = JobMetric.objects.aggregate(
            average=Avg('average_duration')
        )['average'] or 0

        context['recent_logs'] = JobLog.objects.select_related(
            'job'
        ).order_by('-created_at')[:5]

        context['job_chart_data'] = json.dumps({
            'labels': [
                'Pending',
                'Running',
                'Completed',
                'Failed',
            ],
            'values': [
                context['pending_jobs'],
                context['running_jobs'],
                context['completed_jobs'],
                context['failed_jobs'],
            ],
        })

        context['execution_chart_data'] = json.dumps({
            'labels': [
                'Successful',
                'Failed',
            ],
            'values': [
                context['successful_executions'],
                context['failed_executions'],
            ],
        })

        return context


# Job Listing View
class JobListView(ListView):

    model = Job
    template_name = 'jobs/job_list.html'
    context_object_name = 'jobs'

    def get_queryset(self):

        queryset = Job.objects.select_related(
            'category',
            'created_by'
        ).all()

        search_query = self.request.GET.get('search', '')
        category_id = self.request.GET.get('category', '')

        if search_query:
            queryset = queryset.filter(
                name__icontains=search_query
            )

        if category_id:
            queryset = queryset.filter(
                category_id=category_id
            )

        return queryset

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context['categories'] = JobCategory.objects.all()

        context['search_query'] = self.request.GET.get(
            'search', ''
        )

        context['selected_category'] = self.request.GET.get(
            'category', ''
        )

        return context


# Job Detail View
class JobDetailView(DetailView):

    model = Job
    template_name = 'jobs/job_detail.html'
    context_object_name = 'job'


# Job Creation View
class JobCreateView(LoginRequiredMixin, CreateView):

    model = Job
    form_class = JobForm
    template_name = 'jobs/job_form.html'
    success_url = reverse_lazy('job_list')

    def form_valid(self, form):

        form.instance.created_by = self.request.user

        messages.success(
            self.request,
            'Job created successfully!'
        )

        return super().form_valid(form)

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        context['title'] = 'Create New Job'

        return context


# Job Edit View
class JobUpdateView(LoginRequiredMixin, UpdateView):

    model = Job
    form_class = JobForm
    template_name = 'jobs/job_form.html'
    context_object_name = 'job'
    success_url = reverse_lazy('job_list')

    def form_valid(self, form):

        messages.success(
            self.request,
            'Job updated successfully!'
        )

        return super().form_valid(form)

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        context['title'] = 'Edit Job'

        return context


# Job Delete View
class JobDeleteView(LoginRequiredMixin, DeleteView):

    model = Job
    template_name = 'jobs/job_confirm_delete.html'
    context_object_name = 'job'
    success_url = reverse_lazy('job_list')

    def form_valid(self, form):

        messages.success(
            self.request,
            'Job deleted successfully!'
        )

        return super().form_valid(form)


# Job Execution Log Viewer
class JobLogListView(ListView):

    model = JobLog
    template_name = 'jobs/job_logs.html'
    context_object_name = 'logs'
    paginate_by = 20

    def get_queryset(self):

        queryset = JobLog.objects.select_related(
            'job'
        ).order_by('-created_at')

        status = self.request.GET.get('status', '')
        job_id = self.request.GET.get('job', '')

        if status:
            queryset = queryset.filter(status=status)

        if job_id:
            queryset = queryset.filter(job_id=job_id)

        return queryset

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context['jobs'] = Job.objects.all().order_by('name')

        context['selected_status'] = self.request.GET.get(
            'status', ''
        )

        context['selected_job'] = self.request.GET.get(
            'job', ''
        )

        return context


# Schedule List View
class ScheduleListView(ListView):

    model = JobSchedule
    template_name = 'jobs/schedule_list.html'
    context_object_name = 'schedules'

    def get_queryset(self):

        return JobSchedule.objects.select_related(
            'job'
        ).order_by('scheduled_time')

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context['total_schedules'] = JobSchedule.objects.count()

        context['upcoming_schedules'] = JobSchedule.objects.filter(
            is_executed=False
        ).count()

        context['executed_schedules'] = JobSchedule.objects.filter(
            is_executed=True
        ).count()

        return context


# Monitoring View
class MonitoringView(TemplateView):

    template_name = 'jobs/monitoring.html'

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # Job statistics
        context['total_jobs'] = Job.objects.count()

        context['running_jobs'] = Job.objects.filter(
            status='running'
        ).count()

        context['pending_jobs'] = Job.objects.filter(
            status='pending'
        ).count()

        context['completed_jobs'] = Job.objects.filter(
            status='completed'
        ).count()

        context['failed_jobs'] = Job.objects.filter(
            status='failed'
        ).count()

        # Execution metrics
        context['total_executions'] = JobMetric.objects.aggregate(
            total=Sum('total_runs')
        )['total'] or 0

        context['successful_executions'] = JobMetric.objects.aggregate(
            total=Sum('successful_runs')
        )['total'] or 0

        context['failed_executions'] = JobMetric.objects.aggregate(
            total=Sum('failed_runs')
        )['total'] or 0

        context['average_duration'] = JobMetric.objects.aggregate(
            average=Avg('average_duration')
        )['average'] or 0

        # Recent metrics
        context['metrics'] = JobMetric.objects.select_related(
            'job'
        ).order_by('-updated_at')[:10]

        # Recent execution logs
        context['recent_logs'] = JobLog.objects.select_related(
            'job'
        ).order_by('-created_at')[:10]

        # Job status chart
        context['job_chart_data'] = json.dumps({
            'labels': [
                'Pending',
                'Running',
                'Completed',
                'Failed',
            ],
            'values': [
                context['pending_jobs'],
                context['running_jobs'],
                context['completed_jobs'],
                context['failed_jobs'],
            ],
        })

        # Execution results chart
        context['execution_chart_data'] = json.dumps({
            'labels': [
                'Successful',
                'Failed',
            ],
            'values': [
                context['successful_executions'],
                context['failed_executions'],
            ],
        })

        return context
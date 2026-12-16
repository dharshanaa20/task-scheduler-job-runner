from django import forms
from .models import Job


class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            'name',
            'description',
            'category',
            'command',
            'arguments',
            'frequency',
            'cron_expression',
            'schedule_time',
            'max_retries',
            'timeout',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job name',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter job description',
            }),

            'category': forms.Select(attrs={
                'class': 'form-select',
            }),

            'command': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter command',
            }),

            'arguments': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Enter JSON arguments (optional)',
            }),

            'frequency': forms.Select(attrs={
                'class': 'form-select',
            }),

            'cron_expression': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: 0 9 * * *',
            }),

            'schedule_time': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local',
            }),

            'max_retries': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
            }),

            'timeout': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
            }),
        }
from django.test import TestCase
from django.contrib.auth.models import User

from .models import Job, JobCategory


class JobCategoryModelTest(TestCase):

    def test_category_creation(self):
        category = JobCategory.objects.create(
            name="Test Automation",
            description="Testing category creation",
            color="#9F1239"
        )

        self.assertEqual(category.name, "Test Automation")
        self.assertEqual(category.color, "#9F1239")
        self.assertEqual(str(category), "Test Automation")


class JobModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123"
        )

        self.category = JobCategory.objects.create(
            name="Testing",
            description="Testing jobs",
            color="#9F1239"
        )

    def test_job_creation(self):
        job = Job.objects.create(
            name="Test Job",
            description="Testing job creation",
            category=self.category,
            command="system_health_check",
            created_by=self.user
        )

        self.assertEqual(job.name, "Test Job")
        self.assertEqual(job.status, "pending")
        self.assertEqual(job.frequency, "once")
        self.assertEqual(job.created_by, self.user)
        self.assertEqual(job.category, self.category)

    def test_job_string_representation(self):
        job = Job.objects.create(
            name="Sample Job",
            command="system_health_check",
            created_by=self.user
        )

        self.assertEqual(str(job), "Sample Job")
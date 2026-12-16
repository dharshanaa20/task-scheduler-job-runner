from django.contrib import admin
from django.urls import path, include


admin.site.site_header = "Royal Burgundy | Task Scheduler"
admin.site.site_title = "Task Scheduler Admin"
admin.site.index_title = "Task Scheduler Management"


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("jobs.urls")),
]
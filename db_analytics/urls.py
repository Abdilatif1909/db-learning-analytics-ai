from django.contrib import admin
from django.urls import path
from analytics.views import (
    StudentListCreateView,
    SQLTaskListCreateView,
    SubmissionCreateView,
    CompetenceView,
)
urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/students/", StudentListCreateView.as_view(), name="students"),
    path("api/tasks/", SQLTaskListCreateView.as_view(), name="tasks"),
    path("api/submissions/", SubmissionCreateView.as_view(), name="submissions"),
]
urlpatterns += [
    path("api/competence/<int:student_id>/", CompetenceView.as_view(), name="competence"),
]
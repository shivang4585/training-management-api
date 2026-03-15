from django.urls import path
from .views import CourseListCreateView, CourseDetailView

urlpatterns = [
    path('course/', CourseListCreateView.as_view(), name='course-list'),
    path('course/<int:course_id>/', CourseDetailView.as_view(), name='course-detail'),
]
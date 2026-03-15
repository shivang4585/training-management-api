from django.urls import path
from .views import CourseCertificationMappingListCreateAPIView, CourseCertificationMappingDetailAPIView

urlpatterns = [
    path('course-certification-mapping/', CourseCertificationMappingListCreateAPIView.as_view(), name='course-certification-mapping-list-create'),
    path('course-certification-mapping/<int:id>/', CourseCertificationMappingDetailAPIView.as_view(), name='course-certification-mapping-detail'),
]
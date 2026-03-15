from django.urls import path
from .views import CertificationListCreateView, CertificationDetailView

urlpatterns = [
    path('certification/', CertificationListCreateView.as_view(), name='certification-list'),
    path('certification/<int:certification_id>/', CertificationDetailView.as_view(), name='certification-detail'),
]
from django.urls import path
from .views import VendorListCreateView, VendorDetailView

urlpatterns = [
    path('vendor/', VendorListCreateView.as_view(), name='vendor-list'),
    path('vendor/<int:vendor_id>/', VendorDetailView.as_view(), name='vendor-detail'),
]
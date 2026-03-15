from django.urls import path
from .views import VendorProductMappingListCreateAPIView, VendorProductMappingDetailAPIView

urlpatterns = [
    path('vendor-product-mapping/', VendorProductMappingListCreateAPIView.as_view()),
    path('vendor-product-mapping/<int:id>/', VendorProductMappingDetailAPIView.as_view()),
]
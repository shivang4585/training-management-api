from django.urls import path
from .views import ProductCourseMappingDetailAPIView, ProductCourseMappingListCreateAPIView

urlpatterns = [
    path('product-course-mapping/', ProductCourseMappingListCreateAPIView.as_view(), name='product-course-mapping-list-create'),
    path('product-course-mapping/<int:id>/', ProductCourseMappingDetailAPIView.as_view(), name='product-course-mapping-detail'),
]
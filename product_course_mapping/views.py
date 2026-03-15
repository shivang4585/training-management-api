from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import ProductCourseMapping
from .serializer import ProductCourseMappingSerializer


class ProductCourseMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List all product-course mappings.",
        manual_parameters=[
            openapi.Parameter('product_id', openapi.IN_QUERY, description="Filter by product ID", type=openapi.TYPE_INTEGER),
        ],
        responses={200: ProductCourseMappingSerializer(many=True)}
    )
    def get(self, request):
        queryset = ProductCourseMapping.objects.all()
        product_id = request.GET.get("product_id")
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        serializer = ProductCourseMappingSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new product-course mapping.",
        request_body=ProductCourseMappingSerializer,
        responses={201: ProductCourseMappingSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductCourseMappingDetailAPIView(APIView):

    def get_object(self, id):
        try:
            return ProductCourseMapping.objects.get(id=id)
        except ProductCourseMapping.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a product-course mapping by ID.",
        responses={200: ProductCourseMappingSerializer, 404: "Not found"}
    )
    def get(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(ProductCourseMappingSerializer(mapping).data)

    @swagger_auto_schema(
        operation_description="Fully update a product-course mapping.",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a product-course mapping.",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product-course mapping.",
        responses={204: "Deleted", 404: "Not found"}
    )
    def delete(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        mapping.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
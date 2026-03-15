from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Product
from .serializer import ProductSerializer


class ProductListCreateView(APIView):

    @swagger_auto_schema(
        operation_description="List all products. Filter by vendor_id to get products mapped to a vendor.",
        manual_parameters=[
            openapi.Parameter('vendor_id', openapi.IN_QUERY, description="Filter products by vendor ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, description="Filter by active status", type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: ProductSerializer(many=True)}
    )
    def get(self, request):
        queryset = Product.objects.all()
        vendor_id = request.GET.get("vendor_id")
        is_active = request.GET.get("is_active")
        if vendor_id:
            queryset = queryset.filter(vendorproductmapping__vendor_id=vendor_id)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new product.",
        request_body=ProductSerializer,
        responses={201: ProductSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailView(APIView):

    def get_object(self, product_id):
        try:
            return Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a product by ID.",
        responses={200: ProductSerializer, 404: "Not found"}
    )
    def get(self, request, product_id):
        obj = self.get_object(product_id)
        if not obj:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(ProductSerializer(obj).data)

    @swagger_auto_schema(
        operation_description="Fully update a product.",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, product_id):
        obj = self.get_object(product_id)
        if not obj:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a product.",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, product_id):
        obj = self.get_object(product_id)
        if not obj:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product.",
        responses={204: "Deleted", 404: "Not found"}
    )
    def delete(self, request, product_id):
        obj = self.get_object(product_id)
        if not obj:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

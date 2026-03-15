from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import VendorProductMapping
from .serializer import VendorProductMappingSerializer


class VendorProductMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List all vendor-product mappings.",
        manual_parameters=[
            openapi.Parameter('vendor_id', openapi.IN_QUERY, description="Filter by vendor ID", type=openapi.TYPE_INTEGER),
        ],
        responses={200: VendorProductMappingSerializer(many=True)}
    )
    def get(self, request):
        queryset = VendorProductMapping.objects.all()
        vendor_id = request.GET.get("vendor_id")
        if vendor_id:
            queryset = queryset.filter(vendor_id=vendor_id)
        serializer = VendorProductMappingSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new vendor-product mapping.",
        request_body=VendorProductMappingSerializer,
        responses={201: VendorProductMappingSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorProductMappingDetailAPIView(APIView):

    def get_object(self, id):
        try:
            return VendorProductMapping.objects.get(id=id)
        except VendorProductMapping.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a vendor-product mapping by ID.",
        responses={200: VendorProductMappingSerializer, 404: "Not found"}
    )
    def get(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorProductMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Fully update a vendor-product mapping.",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorProductMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a vendor-product mapping.",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a vendor-product mapping.",
        responses={204: "Deleted", 404: "Not found"}
    )
    def delete(self, request, id):
        mapping = self.get_object(id)
        if not mapping:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)
        mapping.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

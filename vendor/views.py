from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import vendor
from .serializer import VendorSerializer


class VendorListCreateView(APIView):

    @swagger_auto_schema(
        operation_description="List all vendors. Optionally filter by is_active.",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, description="Filter by active status", type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: VendorSerializer(many=True)}
    )
    def get(self, request):
        is_active = request.GET.get("is_active")
        queryset = vendor.objects.all()
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        serializer = VendorSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new vendor.",
        request_body=VendorSerializer,
        responses={201: VendorSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorDetailView(APIView):

    def get_object(self, vendor_id):
        try:
            return vendor.objects.get(id=vendor_id)
        except vendor.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a vendor by ID.",
        responses={200: VendorSerializer, 404: "Not found"}
    )
    def get(self, request, vendor_id):
        obj = self.get_object(vendor_id)
        if not obj:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(VendorSerializer(obj).data)

    @swagger_auto_schema(
        operation_description="Fully update a vendor.",
        request_body=VendorSerializer,
        responses={200: VendorSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, vendor_id):
        obj = self.get_object(vendor_id)
        if not obj:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a vendor.",
        request_body=VendorSerializer,
        responses={200: VendorSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, vendor_id):
        obj = self.get_object(vendor_id)
        if not obj:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a vendor.",
        responses={204: "Deleted", 404: "Not found"}
    )
    def delete(self, request, vendor_id):
        obj = self.get_object(vendor_id)
        if not obj:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

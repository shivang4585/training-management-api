from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Certification
from .serializer import CertificationSerializer


class CertificationListCreateView(APIView):

    @swagger_auto_schema(
        operation_description="List all certifications. Filter by course_id to get certifications mapped to a course.",
        manual_parameters=[
            openapi.Parameter('course_id', openapi.IN_QUERY, description="Filter certifications by course ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, description="Filter by active status", type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: CertificationSerializer(many=True)}
    )
    def get(self, request):
        queryset = Certification.objects.all()
        course_id = request.GET.get("course_id")
        is_active = request.GET.get("is_active")
        if course_id:
            queryset = queryset.filter(coursecertificationmapping__course_id=course_id)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        serializer = CertificationSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new certification.",
        request_body=CertificationSerializer,
        responses={201: CertificationSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CertificationDetailView(APIView):

    def get_object(self, certification_id):
        try:
            return Certification.objects.get(id=certification_id)
        except Certification.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a certification by ID.",
        responses={200: CertificationSerializer, 404: "Not found"}
    )
    def get(self, request, certification_id):
        obj = self.get_object(certification_id)
        if not obj:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(CertificationSerializer(obj).data)

    @swagger_auto_schema(
        operation_description="Fully update a certification.",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, certification_id):
        obj = self.get_object(certification_id)
        if not obj:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CertificationSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a certification.",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, certification_id):
        obj = self.get_object(certification_id)
        if not obj:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CertificationSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a certification.",
        responses={204: "Deleted", 404: "Not found"}
    )
    def delete(self, request, certification_id):
        obj = self.get_object(certification_id)
        if not obj:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Course
from .serializer import CourseSerializer


class CourseListCreateView(APIView):

    @swagger_auto_schema(
        operation_description="List all courses. Filter by product_id to get courses mapped to a product.",
        manual_parameters=[
            openapi.Parameter('product_id', openapi.IN_QUERY, description="Filter courses by product ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, description="Filter by active status", type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: CourseSerializer(many=True)}
    )
    def get(self, request):
        queryset = Course.objects.all()
        product_id = request.GET.get("product_id")
        is_active = request.GET.get("is_active")
        if product_id:
            queryset = queryset.filter(productcoursemapping__product_id=product_id)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        serializer = CourseSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new course.",
        request_body=CourseSerializer,
        responses={201: CourseSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseDetailView(APIView):

    def get_object(self, course_id):
        try:
            return Course.objects.get(id=course_id)
        except Course.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a course by ID.",
        responses={200: CourseSerializer, 404: "Not found"}
    )
    def get(self, request, course_id):
        obj = self.get_object(course_id)
        if not obj:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(CourseSerializer(obj).data)

    @swagger_auto_schema(
        operation_description="Fully update a course.",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, course_id):
        obj = self.get_object(course_id)
        if not obj:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a course.",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, course_id):
        obj = self.get_object(course_id)
        if not obj:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a course.",
        responses={204: "Deleted", 404: "Not found"}
    )
    def delete(self, request, course_id):
        obj = self.get_object(course_id)
        if not obj:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Student, Course
from .serializers import StudentSerializer, CourseSerializer


# Allow read-only for anyone; write requires authentication
class IsStaffOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by('-created_at')
    serializer_class = CourseSerializer
    permission_classes = [IsStaffOrReadOnly]


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by('-created_at')
    serializer_class = StudentSerializer
    permission_classes = [IsStaffOrReadOnly]

    @action(detail=True, methods=['post'])
    def enroll(self, request, pk=None):
        """
        Enroll a student in multiple courses.
        Payload example:
        { "course_ids": [1, 2, 3] }
        """
        student = self.get_object()
        course_ids = request.data.get("course_ids", [])

        if not isinstance(course_ids, list):
            return Response({"error": "course_ids must be a list"}, status=400)

        courses = Course.objects.filter(id__in=course_ids)
        student.enrolled_courses.add(*courses)

        return Response({"message": "Student enrolled successfully"})


# Create your views here.

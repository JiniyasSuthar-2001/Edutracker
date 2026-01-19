from rest_framework import serializers
from .models import Student, Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'code', 'created_at']


class StudentSerializer(serializers.ModelSerializer):
    # Show course details when reading
    enrolled_courses = CourseSerializer(many=True, read_only=True)

    # Accept course IDs when writing
    enrolled_course_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        write_only=True,
        queryset=Course.objects.all(),
        source='enrolled_courses'
    )

    class Meta:
        model = Student
        fields = [
            'id', 'first_name', 'last_name', 'email', 'dob',
            'enrolled_courses', 'enrolled_course_ids',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


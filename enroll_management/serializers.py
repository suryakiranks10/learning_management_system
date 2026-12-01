from rest_framework import serializers
from enroll_management.models import Enrollment

from course_management.models import Course
from course_management.serializers import CourseSerializer

class EnrollmentSerializer(serializers.ModelSerializer):

# to show the name of student this is taking from the database taking the string value not like methodfield where we bring new field
    student = serializers.StringRelatedField(read_only=True)

    course_detail = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = ["id","student","course","enrolled_at","completed_at"]

    def get_course_detail(self,obj):

        course_object = Course.objects.get(id=obj.course.id)

        serializer_instance = CourseSerializer(course_object)

        return serializer_instance.data

    
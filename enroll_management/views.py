from django.shortcuts import render,get_object_or_404
from rest_framework.generics import ListAPIView,CreateAPIView
from rest_framework import authentication,permissions
from enroll_management.models import Enrollment
from enroll_management.serializers import EnrollmentSerializer

from course_management.models import Course

# Create your views here.

#only for listing as we dont pass course id in url so need to create new view for create
class EnrollmentListView(ListAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = EnrollmentSerializer

    def get_queryset(self):

        return Enrollment.objects.filter(student=self.request.user)

class EnrollmentCreateView(CreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = EnrollmentSerializer


    def perform_create(self, serializer):

        course_id = self.kwargs.get("pk")

        course_object = get_object_or_404(Course,id=course_id)

        serializer.save(student=self.request.user,course=course_object)
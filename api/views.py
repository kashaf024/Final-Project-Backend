from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Course, Enrollment
from .serializers import (
    UserSerializer, RegisterSerializer,
    CourseSerializer, EnrollmentSerializer
)
from .models import Course, Enrollment, Announcement
from .serializers import (
    UserSerializer, RegisterSerializer,
    CourseSerializer, EnrollmentSerializer, AnnouncementSerializer
)
# Register
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

# Login
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return Response(UserSerializer(user).data)
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)

# Logout
class LogoutView(APIView):
    def post(self, request):
        logout(request)
        return Response({'message': 'Logged out successfully'})

# Get logged in user
class ProfileView(APIView):
    def get(self, request):
        return Response(UserSerializer(request.user).data)

# List & Create courses
class CourseListView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

# Retrieve, Update & Delete a course
class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class EnrollmentListView(generics.ListCreateAPIView):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(
            student=self.request.user,
            status='active'
        )

    def perform_create(self, serializer):
        student = self.request.user
        enrollments = Enrollment.objects.filter(student=student, status='active')

        # Check total credits
        total_credits = sum(e.course.credits for e in enrollments)
        new_course = serializer.validated_data['course']

        if total_credits + new_course.credits > 18:
            from rest_framework.exceptions import ValidationError
            raise ValidationError(
                f'Cannot enroll. You have {total_credits} credits. '
                f'Adding {new_course.credits} credits would exceed the 18 credit limit.'
            )

        # Check for time clash
        new_days = set(new_course.days.split(','))
        for e in enrollments:
            existing_days = set(e.course.days.split(','))
            if new_days & existing_days:
                if (new_course.start_time < e.course.end_time and
                        new_course.end_time > e.course.start_time):
                    from rest_framework.exceptions import ValidationError
                    raise ValidationError(
                        f'Schedule clash with {e.course.code} - {e.course.title}!'
                    )

        serializer.save(student=student)

# Drop a course
class EnrollmentDeleteView(generics.DestroyAPIView):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(student=self.request.user)

class AnnouncementListView(generics.ListAPIView):
    serializer_class = AnnouncementSerializer

    def get_queryset(self):
        return Announcement.objects.filter(is_active=True)

class TranscriptView(generics.ListAPIView):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(
            student=self.request.user,
            status='completed'
        )
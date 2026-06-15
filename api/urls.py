from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, LogoutView, ProfileView,
    CourseListView, CourseDetailView,
    EnrollmentListView, EnrollmentDeleteView
)

from .views import (
    RegisterView, LogoutView, ProfileView,
    CourseListView, CourseDetailView,
    EnrollmentListView, EnrollmentDeleteView,
    AnnouncementListView
)

from .views import (
    RegisterView, LogoutView, ProfileView,
    CourseListView, CourseDetailView,
    EnrollmentListView, EnrollmentDeleteView,
    AnnouncementListView, TranscriptView
)
urlpatterns = [
    path('transcript/', TranscriptView.as_view(), name='transcript'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('courses/', CourseListView.as_view(), name='courses'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'),
    path('enrollments/', EnrollmentListView.as_view(), name='enrollments'),
    path('enrollments/<int:pk>/', EnrollmentDeleteView.as_view(), name='enrollment-delete'),
    path('announcements/', AnnouncementListView.as_view(), name='announcements'),
]
from django.contrib import admin
from .models import Course, Enrollment
from .models import Course, Enrollment, Announcement

admin.site.register(Announcement)
admin.site.register(Course)
admin.site.register(Enrollment)
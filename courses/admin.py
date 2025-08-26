from django.contrib import admin
from .models import Course, Enrollment, Instructors
# Register your models here.


class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'start_date']

admin.site.register(Course,CourseAdmin)
admin.site.register(Enrollment)
admin.site.register(Instructors)
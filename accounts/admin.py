from django.contrib import admin
from .models import Student
# Register your models here.


class StudentAdmin(admin.ModelAdmin):
    search_fields = ['name', 'enrollment_number']

admin.site.register(Student, StudentAdmin)
from django.db import models
from accounts.models import Student
# Create your models here.

class Instructors(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique = True)

    def __str__(self):
        return self.name


class Course(models.Model):

    title = models.CharField(max_length = 100)
    description = models.CharField(max_length = 300)
    instructor = models.ManyToManyField(Instructors)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.title
    

class Enrollment(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.student.name} enrolled in {self.course.title} starting from {self.course.start_date}'
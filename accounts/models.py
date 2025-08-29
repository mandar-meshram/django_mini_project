from django.db import models

# Create your models here.
class Student(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField(unique = True)
    stu_id = models.IntegerField(unique = True)
    dob = models.DateField()
    courses = models.ManyToManyField('courses.Course', through='courses.Enrollment', related_name='students')

    def __str__(self):
        return f'{self.name} with ID : {self.stu_id}' 
    
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.dob.year
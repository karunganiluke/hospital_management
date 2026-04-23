# students/models.py
from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Add student-specific fields here (e.g., student ID, course, etc.)
    student_id = models.CharField(max_length=10, unique=True)  # Example: Student ID
    course = models.CharField(max_length=100)  # 
    
    def __str__(self):
        return self.user.username
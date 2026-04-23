# teachers/models.py
from django.db import models
from django.contrib.auth.models import User

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Add teacher-specific fields here (e.g., subject, etc.)

    def __str__(self):
        return self.user.username
# students/forms.py
from django import forms
from .models import Student
from django.contrib.auth.models import User

class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model = User  # Use User model for authentication fields
        fields = ['username','password', 'email']  # Fields for the User model

    # Additional fields for the Student model
    student_id = forms.CharField(max_length=10)
    course = forms.CharField(max_length=100)

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.set_password(self.cleaned_data['password'])
            user.save()

            # Create and save the student model instance
            student = Student.objects.create(
                user=user,
                student_id=self.cleaned_data['student_id'],
                course=self.cleaned_data['course'],
            )
            return user  # Return the user object
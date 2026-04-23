# teachers/forms.py
from django import forms
from django.contrib.auth.models import User
from .models import Teacher

class TeacherRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        teacher = Teacher(user=user)
        teacher.save()
        return user
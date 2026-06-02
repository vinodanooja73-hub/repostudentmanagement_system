from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15, blank=True, null=True)

class Teacher(models.Model):
    user = models.OneToOneField (
        User,
        on_delete=models.CASCADE,
        related_name='teacher_profile'
    )
    qualification = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(default=0)

class Student(models.Model):
    user = models.OneToOneField (
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )
    course = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=50)
    semester = models.PositiveIntegerField(default=1)

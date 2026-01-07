from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLES = (
        ('Teacher', 'Teacher'),
        ('Student', 'Student'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLES)
    domain = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.user.username} - {self.role} ({self.domain})"

class Task(models.Model):
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    domain = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.domain})"

class Assignment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='submissions', null=True)
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments', null=True)
    
    # Legacy/Redundant but keeping for now or display
    student_name = models.CharField(max_length=100, blank=True, null=True) 
    domain = models.CharField(max_length=20, blank=True, null=True)
    title = models.CharField(max_length=200, blank=True, null=True)
    
    file = models.FileField(upload_to='assignments/')
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    # Grading fields
    grade = models.CharField(max_length=10, blank=True, null=True)
    review = models.TextField(blank=True, null=True)
    due_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.student_name or self.student.username} - {self.task.title if self.task else 'Legacy'}"
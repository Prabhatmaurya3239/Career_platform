from django.db import models


from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('parent', 'Parent'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    phone = models.CharField(max_length=15, blank=True)
    grade = models.CharField(max_length=10, blank=True)  # For students
    
    def __str__(self):
        return f"{self.user.username} - {self.role}"

class AptitudeResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    math_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    logic_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    creativity_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    science_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    commerce_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    recommended_career = models.CharField(max_length=100)
    career_description = models.TextField()
    roadmap = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.recommended_career}"

class College(models.Model):
    STREAM_CHOICES = [
        ('science', 'Science'),
        ('arts', 'Arts'),
        ('commerce', 'Commerce'),
    ]
    
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    stream = models.CharField(max_length=20, choices=STREAM_CHOICES)
    ranking = models.IntegerField()
    description = models.TextField(blank=True)
    website = models.URLField(blank=True)
    
    def __str__(self):
        return f"{self.name} - {self.city}"

class Workshop(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_time = models.DateTimeField()
    meeting_link = models.URLField()
    instructor = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title
    
from django.db import models

class ChatHistory(models.Model):
    user_id = models.CharField(max_length=100)  
    role = models.CharField(max_length=20)  
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

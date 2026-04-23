from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    # Add any additional fields you want for your user model
    # For example, you can add a profile picture field:
    email = models.EmailField(unique=True )
    username = models.CharField(max_length=150, unique=True)
    USERNAME_FIELD = 'email'
    bio = models.TextField(blank=True, null=True)
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.username
    
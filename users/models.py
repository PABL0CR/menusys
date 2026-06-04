from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'     #username por email      #python manage.py makemigrations -> realiza cambios realizados en el model
    REQUIRED_FIELDS = []

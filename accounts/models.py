from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_USER = 'user'
    ROLE_ADMIN = 'admin'
    ROLE_CHOICES = [
        (ROLE_USER, 'User'),
        (ROLE_ADMIN, 'Admin'),
    ]

    display_name = models.CharField(max_length=120, blank=True)
    contact_info = models.CharField(max_length=160, blank=True)
    role = models.CharField(max_length=16, choices=ROLE_CHOICES, default=ROLE_USER)
    blocked_until = models.DateTimeField(null=True, blank=True)
    tokens_invalid_after = models.DateTimeField(null=True, blank=True)
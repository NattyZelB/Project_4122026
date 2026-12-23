from datetime import datetime
from django.db import models
from django.utils import timezone

# Create your models here.
class Contact(models.Model):
    full_name = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100, blank=True)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100, blank=True)
    subjects = models.CharField(max_length=100, blank=True)
    message = models.TextField(blank=True)
    create_date = models.DateTimeField(default=timezone.now, blank=True)

    def __str__(self):
        return self.email
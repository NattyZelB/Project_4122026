from datetime import datetime
from django.db import models

# Create your models here.
class Contact(models.Model):
    full_name = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    email= models.CharField(max_length= 100)
    phone = models.CharField(max_length=100)
    subjects = models.CharField(max_length=100)
    message = models.TextField(blank=True)
    create_date = models.DateTimeField(blank=True, default= datetime.now)

    def __str__(self):
        return self.email
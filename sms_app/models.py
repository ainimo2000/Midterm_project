from django.db import models

class Message(models.Model):
    phone = models.CharField(max_length=13)
    message = models.CharField(max_length=160)
    status = models.CharField(max_length=20, default='Not sent')
    created = models.DateTimeField(auto_now_add=True)

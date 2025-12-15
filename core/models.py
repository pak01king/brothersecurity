from django.db import models

# Create your models here.

class ContactRequest(models.Model):
    SERVICE_CHOICES = [
      ('Camere video', 'Camere video'),
      ('Sisteme de alarma', 'Sisteme de alarma'),
      (' Sisteme incendiu', ' Sisteme incendiu'),
      (' Mentenanta','Mententanta'),
      ('Altele', 'Altele'),


    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service}"
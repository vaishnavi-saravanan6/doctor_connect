from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Appointment(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor_name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.doctor_name} with {self.patient.username} on {self.date} at {self.time}"

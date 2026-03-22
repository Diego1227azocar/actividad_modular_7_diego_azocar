from django.db import models
from django.core.exceptions import ValidationError

class Paciente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    edad = models.IntegerField()
    fecha_nacimiento = models.DateField()

    def __str__(self):
        return self.nombre


class Doctor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    edad = models.IntegerField()
    fecha_nacimiento = models.DateField()
    especialidad = models.CharField(max_length=100)
    def clean(self):
        if self.edad < 18:
            raise ValidationError("El doctor debe ser mayor de 18 años.")


    def __str__(self):
        return f"{self.nombre} {self.apellido}"



class HoraMedica(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField()
    motivo = models.TextField()

    def __str__(self):
        return f"{self.fecha} - {self.hora}"
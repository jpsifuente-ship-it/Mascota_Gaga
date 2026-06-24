from django.db import models

class Refugio(models.Model):
    nombre = models.CharField(max_length=50)
    direccion = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    def __str__(self):
        return self.nombre
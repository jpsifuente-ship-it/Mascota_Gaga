from django.db import models

from apps.refugio.models import Refugio

class Mascota(models.Model): 
    nombre = models.CharField(max_length=50)
    raza = models.CharField(max_length=50)
    edad = models.IntegerField()
    disponible = models.BooleanField(default=True)
    refugio = models.ForeignKey(Refugio, on_delete=models.CASCADE)
    descripcion = models.TextField()
    def __str__(self):
        return self.nombre
    
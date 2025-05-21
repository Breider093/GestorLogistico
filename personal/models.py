# personal/models.py
from django.db import models

class Responsable(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    documento = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    cargo = models.CharField(max_length=100, blank=True, null=True)
    estado = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Responsable'
        verbose_name_plural = 'Responsables'
        
    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Transportador(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    documento = models.CharField(max_length=20, unique=True)
    licencia = models.CharField(max_length=20, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    estado = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Transportador'
        verbose_name_plural = 'Transportadores'
        
    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Vehiculo(models.Model):
    placa = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50, blank=True, null=True)
    modelo = models.CharField(max_length=50, blank=True, null=True)
    capacidad = models.CharField(max_length=50, blank=True, null=True)
    estado = models.BooleanField(default=True)
    transportador = models.ForeignKey(Transportador, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = 'Vehículo'
        verbose_name_plural = 'Vehículos'
        
    def __str__(self):
        return f"{self.placa} - {self.marca} {self.modelo}"
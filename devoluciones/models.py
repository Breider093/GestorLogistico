# devoluciones/models.py
from django.db import models
from clientes.models import Cliente
from inventario.models import Producto
from usuarios.models import Usuario
from remisiones.models import Remision
from personal.models import Transportador, Vehiculo

class Devolucion(models.Model):
    ESTADO_CHOICES = (
        ('COMPLETADA', 'Completada'),
        ('PARCIAL', 'Parcial'),
        ('PENDIENTE', 'Pendiente'),
    )
    
    numero = models.CharField(max_length=20, unique=True)
    remision = models.ForeignKey(Remision, on_delete=models.SET_NULL, null=True, blank=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    fecha_devolucion = models.DateField()
    observaciones = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='COMPLETADA')
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    transportador = models.ForeignKey(Transportador, on_delete=models.SET_NULL, null=True, blank=True)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = 'Devolución'
        verbose_name_plural = 'Devoluciones'
        
    def __str__(self):
        return f"Devolución #{self.numero} - {self.cliente.razon_social}"

class DetalleDevolucion(models.Model):
    ESTADO_DEVOLUCION_CHOICES = (
        ('BUENO', 'Bueno'),
        ('DAÑADO', 'Dañado'),
        ('INCOMPLETO', 'Incompleto'),
    )
    
    devolucion = models.ForeignKey(Devolucion, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    estado_devolucion = models.CharField(max_length=50, choices=ESTADO_DEVOLUCION_CHOICES, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Detalle de Devolución'
        verbose_name_plural = 'Detalles de Devoluciones'
        
    def __str__(self):
        return f"Detalle de {self.devolucion.numero} - {self.producto.descripcion}"
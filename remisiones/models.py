# remisiones/models.py
from django.db import models
from clientes.models import Cliente
from inventario.models import Producto
from usuarios.models import Usuario
from ventas.models import Factura
from personal.models import Transportador, Vehiculo, Responsable

class Remision(models.Model):
    ESTADO_CHOICES = (
        ('ACTIVA', 'Activa'),
        ('DEVUELTA', 'Devuelta'),
        ('FACTURADA', 'Facturada'),
    )
    
    numero = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    fecha_emision = models.DateField()
    fecha_devolucion_estimada = models.DateField(blank=True, null=True)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)
    iva = models.DecimalField(max_digits=12, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='ACTIVA')
    observaciones = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    factura = models.ForeignKey(Factura, on_delete=models.SET_NULL, null=True, blank=True)
    transportador = models.ForeignKey(Transportador, on_delete=models.SET_NULL, null=True, blank=True)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True)
    responsable = models.ForeignKey(Responsable, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = 'Remisión'
        verbose_name_plural = 'Remisiones'
        
    def __str__(self):
        return f"Remisión #{self.numero} - {self.cliente.razon_social}"

class DetalleRemision(models.Model):
    remision = models.ForeignKey(Remision, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)
    iva = models.DecimalField(max_digits=12, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    
    class Meta:
        verbose_name = 'Detalle de Remisión'
        verbose_name_plural = 'Detalles de Remisiones'
        
    def __str__(self):
        return f"Detalle de {self.remision.numero} - {self.producto.descripcion}"
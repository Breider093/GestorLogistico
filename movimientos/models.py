# movimientos/models.py
from django.db import models
from inventario.models import Producto
from usuarios.models import Usuario
from ventas.models import Factura
from remisiones.models import Remision
#from compras.models import OrdenCompra
from devoluciones.models import Devolucion

class EntradaInventario(models.Model):
    TIPO_CHOICES = (
        ('COMPRA', 'Compra'),
        ('DEVOLUCION', 'Devolución'),
        ('AJUSTE', 'Ajuste'),
    )
    
    fecha = models.DateField()
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES)
    referencia = models.CharField(max_length=50, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    devolucion = models.ForeignKey(Devolucion, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = 'Entrada de Inventario'
        verbose_name_plural = 'Entradas de Inventario'
        
    def __str__(self):
        return f"Entrada {self.tipo} - {self.fecha}"

class DetalleEntradaInventario(models.Model):
    entrada = models.ForeignKey(EntradaInventario, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    
    class Meta:
        verbose_name = 'Detalle de Entrada de Inventario'
        verbose_name_plural = 'Detalles de Entradas de Inventario'
        
    def __str__(self):
        return f"Detalle de entrada - {self.producto.descripcion} ({self.cantidad})"

class SalidaInventario(models.Model):
    TIPO_CHOICES = (
        ('VENTA', 'Venta'),
        ('REMISION', 'Remisión'),
        ('AJUSTE', 'Ajuste'),
    )
    
    fecha = models.DateField()
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES)
    referencia = models.CharField(max_length=50, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    factura = models.ForeignKey(Factura, on_delete=models.SET_NULL, null=True, blank=True)
    remision = models.ForeignKey(Remision, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = 'Salida de Inventario'
        verbose_name_plural = 'Salidas de Inventario'
        
    def __str__(self):
        return f"Salida {self.tipo} - {self.fecha}"

class DetalleSalidaInventario(models.Model):
    salida = models.ForeignKey(SalidaInventario, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    
    class Meta:
        verbose_name = 'Detalle de Salida de Inventario'
        verbose_name_plural = 'Detalles de Salidas de Inventario'
        
    def __str__(self):
        return f"Detalle de salida - {self.producto.descripcion} ({self.cantidad})"
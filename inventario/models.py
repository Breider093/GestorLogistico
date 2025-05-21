# inventario/models.py
from django.db import models
from proveedores.models import Proveedor
from productos.models import Producto

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        
    def __str__(self):
        return self.nombre

class Inventario(models.Model):
    producto = models.OneToOneField(Producto, on_delete=models.CASCADE)
    saldo_proveedor = models.IntegerField(default=0)
    remisiones = models.IntegerField(default=0)
    devoluciones = models.IntegerField(default=0)
    reposiciones = models.IntegerField(default=0)
    en_alquiler = models.IntegerField(default=0)
    en_bodega = models.IntegerField(default=0)
    ultima_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Inventario'
        verbose_name_plural = 'Inventarios'
        
    def __str__(self):
        return f"Inventario de {self.producto.descripcion}"

class Kardex(models.Model):
    TIPO_MOVIMIENTO_CHOICES = (
        ('ENTRADA', 'Entrada'),
        ('SALIDA', 'Salida'),
    )
    
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    tipo_movimiento = models.CharField(max_length=50, choices=TIPO_MOVIMIENTO_CHOICES)
    referencia = models.CharField(max_length=50)
    cantidad = models.IntegerField()
    saldo_anterior = models.IntegerField()
    saldo_actual = models.IntegerField()
    usuario = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT)
    
    class Meta:
        verbose_name = 'Kardex'
        verbose_name_plural = 'Kardex'
        
    def __str__(self):
        return f"{self.tipo_movimiento} - {self.producto.descripcion} - {self.fecha}"
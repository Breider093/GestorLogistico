from django.db import models
from core.models import Empresa

class Producto(models.Model):
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('mantenimiento', 'Mantenimiento'),
    ]

    TIPO_PRODUCTO_CHOICES = [
        ('herramienta', 'Herramienta'),
        ('maquinaria', 'Maquinaria'),
        ('material', 'Material'),
        # Puedes agregar más tipos si lo necesitas
    ]

    id_producto = models.AutoField(primary_key=True)
    id_empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE)

    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(null=True, blank=True)
    
    tipo_producto = models.CharField(
        max_length=30,
        choices=TIPO_PRODUCTO_CHOICES
    )

    peso_kg = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name="Peso (Kg)"
    )

    precio_venta = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    precio_alquiler = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    precio_reposicion = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    stock_disponible = models.IntegerField(default=0)

    manual = models.FileField(
        upload_to='manuales/',
        null=True,
        blank=True
    )

    ficha_tecnica = models.FileField(
        upload_to='fichas_tecnicas/',
        null=True,
        blank=True
    )

    categoria = models.CharField(max_length=50)

    estado = models.CharField(
        max_length=20,
        default='activo',
        choices=ESTADO_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    created_by = models.CharField(max_length=50)
    updated_by = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"


class ProductoProveedor(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='proveedores')
    proveedor = models.ForeignKey('proveedores.Proveedor', on_delete=models.CASCADE, related_name='productos')
    subarriendo = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    habilitado = models.BooleanField(default=True)
    fecha_vinculacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Producto-Proveedor'
        verbose_name_plural = 'Productos-Proveedores'
        unique_together = ('producto', 'proveedor')  # Evita duplicados
        
    def __str__(self):
        return f"{self.producto.nombre} - {self.proveedor.nombre}"

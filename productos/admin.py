from django.contrib import admin
from .models import Producto, ProductoProveedor

# Register your models here.
admin.site.register(Producto)
admin.site.register(ProductoProveedor)

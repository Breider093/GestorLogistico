from django.db import models

class Empresa(models.Model):
    id_empresa = models.AutoField(primary_key=True)
    nombre_empresa = models.CharField(max_length=100, unique=True)
    nit = models.CharField(max_length=20, unique=True)
    direccion = models.CharField(max_length=200, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(max_length=100, null=True, blank=True)
    estado = models.CharField(max_length=20, default='activa', choices=[('activa', 'Activa'), ('inactiva', 'Inactiva')])
    fecha_registro = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    created_by = models.CharField(max_length=50)
    updated_by = models.CharField(max_length=50, null=True, blank=True)

class Auditoria(models.Model):
    id_auditoria = models.AutoField(primary_key=True)
    tabla = models.CharField(max_length=50)
    accion = models.CharField(max_length=20, choices=[('INSERT', 'Insert'), ('UPDATE', 'Update'), ('DELETE', 'Delete')])
    id_registro = models.IntegerField()
    datos_anteriores = models.JSONField(null=True, blank=True)
    datos_nuevos = models.JSONField(null=True, blank=True)
    usuario = models.CharField(max_length=50)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    id_empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE)
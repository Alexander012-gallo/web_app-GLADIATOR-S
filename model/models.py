# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models

class Cliente(models.Model):
    id_cliente = models.CharField(primary_key=True, max_length=10)
    nombre_cliente = models.CharField(max_length=25)
    apellido_cliente = models.CharField(max_length=25)
    edad = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=30)
    telefono = models.CharField(max_length=10)

    class Meta:
        managed = False
        db_table = 'cliente'


class Inscripcion(models.Model):
    id_inscripcion = models.AutoField(primary_key=True)
    fecha_inscripcion = models.DateField()
    estado_asistencia = models.CharField(max_length=11)
    id_cliente = models.ForeignKey(Cliente, models.DO_NOTHING, db_column='id_cliente')
    id_clase = models.CharField(max_length=10)

    class Meta:
        managed = False
        db_table = 'inscripcion'


class Membresia(models.Model):
    id_membresia = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=10, blank=True, null=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    id_cliente = models.ForeignKey(Cliente, models.DO_NOTHING, db_column='id_cliente')
    estado = models.CharField(max_length=9)

    class Meta:
        managed = False
        db_table = 'membresia'

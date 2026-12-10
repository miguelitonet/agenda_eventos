from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    descripcion = models.TextField(blank=True)
    class Meta:
        ordering = ["nombre"]
        verbose_name = "categoria"
        verbose_name_plural = "categorias"
    
    def __str__(self):
        return self.nombre

class Ubicacion(models.Model):
    nombre = models.CharField(max_length=120, unique = True)
    direccion = models.CharField(max_length=200, blank=True)
    capacidad_maxima = models.PositiveBigIntegerField(null= True, blank=True)
    es_virtual = models.BooleanField(default=True)
    url_acceso = models.URLField(True)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "ubicacion"
        verbose_name_plural = "ubicaciones"

    def __str__(self):
        return self.nombre

class Evento(models.Model):
    class Estado(models.TextChoices):
        BORRADOR = "BORRADOR", "Borrador"
        PROGRAMADO = "PROGRAMADO", "Programado"
        EN_CURSO = "EN_CURSO", "En curso"
        CANCELADO = "CANCELADO", "Cancelado"
        FINALIZADO = "FINALIZADO", "Finalizado"

    titulo = models.CharField(max_length=120)
    descripcion = models.TextField()
    categoria= models.ForeignKey(
        Categoria, 
        on_delete= models.PROTECT, 
        related_name="eventos",
    )
    ubicacion = models.ForeignKey(
        Ubicacion,
        on_delete=models.PROTECT,
        related_name="eventos",
        null=True,
        blank=True,
    )
    organizador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="eventos_organizador",
        null=True,
        blank=True,
    )
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField(null=True, blank=True)
    lugar = models.CharField(max_length=150)
    cupo = models.PositiveIntegerField(default=50)
    imagen = models.ImageField(upload_to="eventos/", blank=True)
    publicado = models.BooleanField(default=True)
    estado = models.CharField(
        max_length=15,
        choices=Estado.choices,
        default=Estado.PROGRAMADO,
    )
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["fecha_inicio"]
        verbose_name = "evento"
        verbose_name_plural = "eventos"
        indexes = [
            models.Index(fields=["fecha_inicio", "publicado"]),
        ]

    def clean(self):
        if self.fecha_fin and self.fecha_fin < self.fecha_inicio:
            raise ValidationError({"fecha_fin": "La fecha fin no puede ser anterior a la fecha inicio"})
        if not self.ubicacion and not self.lugar:
            raise ValidationError("Debes indicar una ubicacion regsitrada o un lugar.")

    def __str__(self):
        return self.titulo

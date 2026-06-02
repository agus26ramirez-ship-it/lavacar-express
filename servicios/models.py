from django.db import models

class Servicio(models.Model):
    TIPO_CHOICES = [
        ('basico', 'Lavado Básico'),
        ('completo', 'Lavado Completo'),
        ('encerado', 'Encerado'),
        ('interior', 'Limpieza Interior'),
    ]
    VEHICULO_CHOICES = [
        ('sedan', 'Sedán'),
        ('suv', 'SUV'),
        ('pickup', 'Pickup'),
        ('moto', 'Moto'),
    ]
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('completado', 'Completado'),
    ]

    cliente = models.CharField(max_length=100)
    placa = models.CharField(max_length=20)
    tipo_vehiculo = models.CharField(max_length=20, choices=VEHICULO_CHOICES)
    tipo_servicio = models.CharField(max_length=20, choices=TIPO_CHOICES)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    fecha_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.cliente} - {self.placa} - {self.tipo_servicio}"

    class Meta:
        ordering = ['-fecha_hora']
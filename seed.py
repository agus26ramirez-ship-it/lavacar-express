import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lavacar_project.settings')
django.setup()

from servicios.models import Servicio

clientes = [
    'Carlos Mora', 'Ana Jiménez', 'Luis Pérez', 'María González',
    'Diego Solís', 'Laura Castro', 'José Vargas', 'Andrea Quesada',
    'Andrés Rojas', 'Sofía Méndez',
]

placas = ['CRC-123', 'SJO-456', 'CAR-789', 'HER-321', 'LIM-654',
          'GUA-987', 'PUN-147', 'ALJ-258', 'DEP-369', 'MOR-741']

servicios = [
    ('basico', 3500),
    ('completo', 6000),
    ('encerado', 9000),
    ('interior', 7500),
]

vehiculos = ['sedan', 'suv', 'pickup', 'moto']
estados = ['completado', 'completado', 'completado', 'pendiente', 'en_proceso']
horas = [7, 8, 8, 9, 10, 11, 12, 12, 13, 14, 15, 16]

print("Insertando datos...")
Servicio.objects.all().delete()

for i in range(150):
    servicio, precio = random.choice(servicios)
    dias = random.randint(0, 60)
    hora = random.choice(horas)
    fecha = datetime.now() - timedelta(days=dias)
    fecha = fecha.replace(hour=hora, minute=random.randint(0, 59))

    Servicio.objects.create(
        cliente=random.choice(clientes),
        placa=random.choice(placas),
        tipo_vehiculo=random.choice(vehiculos),
        tipo_servicio=servicio,
        precio=precio,
        estado=random.choice(estados),
        fecha_hora=fecha,
    )

print(f"✅ Se insertaron {Servicio.objects.count()} servicios correctamente.")
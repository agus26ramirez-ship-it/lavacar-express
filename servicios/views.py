from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Sum, Count
from django.db.models.functions import ExtractHour
from .models import Servicio

def inicio(request):
    total_servicios = Servicio.objects.count()
    total_ingresos = Servicio.objects.aggregate(Sum('precio'))['precio__sum'] or 0
    completados = Servicio.objects.filter(estado='completado').count()
    pendientes = Servicio.objects.filter(estado='pendiente').count()
    ultimos = Servicio.objects.all()[:10]

    return render(request, 'servicios/inicio.html', {
        'total_servicios': total_servicios,
        'total_ingresos': total_ingresos,
        'completados': completados,
        'pendientes': pendientes,
        'ultimos': ultimos,
    })

def registrar(request):
    if request.method == 'POST':
        cliente = request.POST.get('cliente')
        placa = request.POST.get('placa')
        tipo_vehiculo = request.POST.get('tipo_vehiculo')
        tipo_servicio = request.POST.get('tipo_servicio')
        precio = request.POST.get('precio')
        estado = request.POST.get('estado')

        Servicio.objects.create(
            cliente=cliente,
            placa=placa,
            tipo_vehiculo=tipo_vehiculo,
            tipo_servicio=tipo_servicio,
            precio=precio,
            estado=estado,
        )
        messages.success(request, 'Servicio registrado correctamente.')
        return redirect('inicio')

    return render(request, 'servicios/registrar.html')

def top_servicios(request):
    servicios = (
        Servicio.objects.values('tipo_servicio')
        .annotate(total=Count('id'))
        .order_by('-total')[:5]
    )
    max_total = servicios[0]['total'] if servicios else 1
    return render(request, 'servicios/top_servicios.html', {
        'servicios': servicios,
        'max_total': max_total,
    })

def horarios(request):
    horas = (
        Servicio.objects.annotate(hora=ExtractHour('fecha_hora'))
        .values('hora')
        .annotate(total=Count('id'))
        .order_by('hora')
    )
    horas_data = []
    max_total = max([h['total'] for h in horas], default=1)
    for h in horas:
        total = h['total']
        if total >= 15:
            nivel, color = 'pico', 'danger'
        elif total >= 8:
            nivel, color = 'alto', 'warning'
        else:
            nivel, color = 'normal', 'success'
        horas_data.append({
            'hora': f"{h['hora']}:00",
            'total': total,
            'nivel': nivel,
            'color': color,
            'porcentaje': round((total / max_total) * 100),
        })
    return render(request, 'servicios/horarios.html', {'horas_data': horas_data})
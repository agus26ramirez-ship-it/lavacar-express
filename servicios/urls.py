from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('registrar/', views.registrar, name='registrar'),
    path('top-servicios/', views.top_servicios, name='top_servicios'),
    path('horarios/', views.horarios, name='horarios'),
]
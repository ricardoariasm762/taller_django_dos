from django.urls import path
from . import views

app_name = 'solicitudes'

urlpatterns = [
    path('nueva/', views.nueva_solicitud, name='nueva'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
]

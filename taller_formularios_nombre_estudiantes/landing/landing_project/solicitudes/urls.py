from django.urls import path
from . import views

app_name = 'solicitudes'

urlpatterns = [
    path('', views.index_redirect, name='index'),
    path('nueva/', views.nueva_solicitud, name='nueva'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
]

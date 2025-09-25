from django.db import models

TIPOS_SOLICITUD = [
    ('academica', 'Académica'),
    ('administrativa', 'Administrativa'),
    ('tecnica', 'Técnica'),
    ('otra', 'Otra'),
]

class Solicitud(models.Model):
    nombre_solicitante = models.CharField(max_length=150)
    documento_identidad = models.CharField(max_length=50)
    correo_electronico = models.EmailField()
    telefono_contacto = models.CharField(max_length=20, blank=True, null=True)
    tipo_solicitud = models.CharField(max_length=20, choices=TIPOS_SOLICITUD)
    asunto = models.CharField(max_length=150)
    descripcion_detallada = models.TextField()
    fecha_solicitud = models.DateField()
    archivo_adjunto = models.FileField(upload_to='solicitudes/', blank=True, null=True)

    def __str__(self):
        return f"{self.asunto} - {self.nombre_solicitante}"

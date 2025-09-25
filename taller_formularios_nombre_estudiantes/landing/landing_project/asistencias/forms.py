from django import forms
from .models import Asistencia

class DateInput(forms.DateInput):
    input_type = 'date'

class TimeInput(forms.TimeInput):
    input_type = 'time'

class AsistenciaForm(forms.ModelForm):
    class Meta:
        model = Asistencia
        fields = '__all__'
        widgets = {
            'fecha_asistencia': DateInput(),
            'hora_ingreso': TimeInput(),
            'hora_salida': TimeInput(),
        }

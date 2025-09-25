from django import forms
from .models import Solicitud

class DateInput(forms.DateInput):
    input_type = 'date'

class SolicitudForm(forms.ModelForm):
    class Meta:
        model = Solicitud
        fields = '__all__'
        widgets = {
            'fecha_solicitud': DateInput(),
        }

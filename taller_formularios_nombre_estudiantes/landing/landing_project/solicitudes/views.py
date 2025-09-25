from django.shortcuts import render, redirect
from .forms import SolicitudForm

def index_redirect(request):
    return redirect('solicitudes:nueva')

def nueva_solicitud(request):
    if request.method == 'POST':
        form = SolicitudForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('solicitudes:confirmacion')
    else:
        form = SolicitudForm()
    return render(request, 'solicitudes/solicitud_form.html', {'form': form})

def confirmacion(request):
    return render(request, 'solicitudes/confirmacion.html')

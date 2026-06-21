from django.shortcuts import render, redirect
from django.contrib import messages
from model.models import Cliente, Inscripcion
import requests

#def view_inscripcion(request):
#   return render(request,'inscribir_cliente.html')

def registrar_inscripcion(request):
    if request.method == 'POST':
        fecha_inscripcion_form = request.POST.get('fecha_inscripcion')
        estado_form = request.POST.get('estado_asistencia')
        cliente_form = request.POST.get('id_cliente')
        clase_form = request.POST.get('id_clase')

        cliente = Cliente.objects.get(pk=cliente_form)

        Inscripcion.objects.create(
            fecha_inscripcion = fecha_inscripcion_form,
            estado_asistencia = estado_form,
            id_cliente = cliente,
            id_clase = clase_form
        )

        messages.success (request, "Inscripcion guardada exitosamente.")
        return redirect ('register')
    return render(request, 'inscribir_cliente.html', ob_clases())

def ob_clases():
    clase_externa = []
    try:
        response = requests.get("http://127.0.0.1:8001/ws/clases/")
        if response.status_code == 200:
            clase_externa = response.json()
    except:
        pass

    return {
        'clientes': Cliente.objects.all(),
        'clases': clase_externa
    }
from django.shortcuts import render, redirect
from django.contrib import messages 
from model.models import Cliente, Membresia

def registrar_cliente(request):
    if request.method == "POST":
        id_cliente_form = request.POST.get('id_cliente')
        nombre_cliente_form = request.POST.get('nombre_cliente')
        apellido_ciente_form = request.POST.get('apellido_cliente')
        edad_form = request.POST.get('edad')
        correo_form = request.POST.get('correo')
        telefono_form = request.POST.get('telefono')

        cliente = Cliente.objects.create (
            id_cliente = id_cliente_form,
            nombre_cliente = nombre_cliente_form,
            apellido_cliente = apellido_ciente_form,
            edad = edad_form,
            correo = correo_form,
            telefono = telefono_form
        )

        tipo_form = request.POST.get('tipo')
        fecha_inicio_form = request.POST.get('fecha_inicio')
        fecha_fin_form = request.POST.get('fecha_fin')
        estado_form = request.POST.get('estado')

        Membresia.objects.create(
            tipo=tipo_form,
            fecha_inicio = fecha_inicio_form,
            fecha_fin = fecha_fin_form,
            estado = estado_form,
            id_cliente = cliente #Relación con el cliente
        )

        messages.success(request, "Cliente registrado exitosamente")
        return redirect ('registro') #Limpiar la pantalla
    
    return render(request, 'registrar_cliente.html')

def login_view(request):
    return render (request, 'login.html')
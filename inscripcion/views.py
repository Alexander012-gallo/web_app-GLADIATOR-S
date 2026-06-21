from django.shortcuts import render, redirect
from django.contrib import messages
from model.models import Inscripcion

def view_inscripcion(request):
    return render(request,'inscribir_cliente.html')
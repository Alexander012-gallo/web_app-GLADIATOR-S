from django.urls import path
from .views import registrar_inscripcion

urlpatterns = [
   path('registrar_inscripcion/', registrar_inscripcion, name='register'),
   ]
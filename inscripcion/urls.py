from django.urls import path
from .views import view_inscripcion

urlpatterns = [
   path('inscripcion/', view_inscripcion, name='inscripcion')
   ]
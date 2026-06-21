from django.urls import path
from .views import registrar_cliente, login_view

urlpatterns = [path('registro/', registrar_cliente, name='registro'),
               path('login/', login_view, name='login')
               ]
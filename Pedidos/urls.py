from django.urls import path
from . import views
app_name='Carro'

urlpatterns=[

    path('', views.procesar_pedidos, name="procesar_pedidos"),
]
from django.urls import path
from TiendaApp import views

urlpatterns=[

    path('Tienda/', views.Tienda, name="Tienda"),

]
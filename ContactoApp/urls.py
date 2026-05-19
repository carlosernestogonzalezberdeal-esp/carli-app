from django.urls import path
from ContactoApp import views

urlpatterns=[

    path('Contacto/', views.Contacto, name="Contacto"),

]
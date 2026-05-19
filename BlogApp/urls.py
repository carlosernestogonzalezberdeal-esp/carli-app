from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from BlogApp import views

urlpatterns=[

    path('Blog/', views.Blog, name="Blog"),
    path('Blog/Categoria/<int:categoria_id>/', views.categoria, name="categoria"),

]
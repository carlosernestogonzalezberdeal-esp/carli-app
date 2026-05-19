from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, authenticate
from django.contrib.auth import login, logout
from django.contrib import messages

# Create your views here.

class VRegistro(View):



    def get(self, request):
        form = UserCreationForm()
        return render(request, "Registro/Registro.html", {"form": form})

    def post(self, request):
        form = UserCreationForm(request.POST)
        
        if form.is_valid():
        
            usuario= form.save()

            login(request, usuario)

            return redirect('home')
        
        else:
            for i in form.error_messages:
                messages.error(request, form.error_messages[i])

            return render(request, "Registro/Registro.html", {"form": form})


def Cerrar_sesion(request):
    logout(request)
    return redirect('home')


def logear(request):

    if request.method == "POST":
        form=AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            nombre_usuario=form.cleaned_data.get("username")
            contra=form.cleaned_data.get("password")
            usuario = authenticate(request, username=nombre_usuario, password=contra)

            if usuario is not None:
                login(request, usuario)
                return redirect('home')
            
            else:
                messages.error(request, "Usuario no encontrado")
        
        else:
            messages.error(request, "Informacion no válida")



    form=AuthenticationForm()
    
    return render(request, "Login/login.html", {"login": form})

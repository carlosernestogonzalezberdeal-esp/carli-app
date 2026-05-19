from django.shortcuts import render, redirect
from .forms import FormularioContacto
from django.core.mail import EmailMessage

# Create your views here.

def Contacto(request):
    formulario_contacto = FormularioContacto()

    if request.method == "POST":
        formulario_contacto = FormularioContacto(data=request.POST)

        if formulario_contacto.is_valid():
            nombre = request.POST.get("nombre")
            email = request.POST.get("email")
            contenido = request.POST.get("contenido")
            
            email=EmailMessage("Mensaje de App Django",
             f"El usuario con nombre {nombre} desde la direccion {email} te escribe lo siguiente: \n{contenido}",
             "",["carlosernestogonzalezberdeal@gmail.com"], reply_to=[email])

            try:
                email.send()

                return redirect("/Contacto/?valido")

            except:
                return redirect("/Contacto/?novalido")
        


    return render (request, "ContactoApp/Contacto.html", {"mi_formulario": formulario_contacto})



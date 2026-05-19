from django.contrib import admin
from .models import CategoriaProd, Producto

# Register your models here.


class CategoriaProdAdmin(admin.ModelAdmin):
    readonly_fields = ("created", "updated")

class ProductosAdmin(admin.ModelAdmin):
    readonly_fields = ("created", "updated")
    list_display=["nombre", "categorias"]

    

admin.site.register(CategoriaProd, CategoriaProdAdmin)
admin.site.register(Producto, ProductosAdmin)

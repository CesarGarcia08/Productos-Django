from django.contrib import admin
from .models import *

@admin.register(Gorras)
class GorrasAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'color', 'cantidad', 'tipo', 'precio', 'disponible')
    list_filter = ('disponible', 'color')
    search_fields = ('nombre', 'cantidad')
    ordering = ('precio',)

admin.site.register(Categoria)

    

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria')
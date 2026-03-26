from django.shortcuts import render, redirect
from .models import Gorras

# Create your views here.

def listarGorras(request):
    gorras = Gorras.objects.all()
    return render(request, 'gorras.html', {'gorras' : gorras})

def crearGorra(request):
    gorras = Gorras.objects.all()
     
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        color = request.POST.get('color')
        cantidad = request.POST.get('cantidad')
        tipo = request.POST.get('tipo')
        precio = request.POST.get('precio')
        disponible = request.POST.get('disponible') == 'on'

        Gorras.objects.create(nombre=nombre, color=color, cantidad=cantidad, tipo=tipo, precio=precio, disponible=disponible)

        return redirect('lista')
    
    else:
        return render(request, 'gorras.html', {'gorras':gorras, 'accion':'crear'})
    
def eliminarGorra(request, id):
    eliminar = Gorras.objects.get(id=id)
    eliminar.delete()

    return redirect('lista')

def actualizarGorra(request, id):
    gorra = Gorras.objects.get(id=id)
    if request.method == 'POST':
        gorra.nombre = request.POST.get('nombre')
        gorra.color = request.POST.get('color')
        gorra.cantidad = request.POST.get('cantidad')
        gorra.tipo = request.POST.get('tipo')
        gorra.precio = request.POST.get('precio')
        gorra.disponible = request.POST.get('disponible') == 'on'
        
        gorra.save()

        return redirect('lista')
    
    else:
        return render (request, 'gorras.html', {'gorra':gorra, 'accion':'actualizar'})
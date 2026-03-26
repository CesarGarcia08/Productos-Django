from django.db import models

# Create your models here.

class Gorras(models.Model):
    nombre = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    cantidad = models.IntegerField(null=True, blank=True)
    tipo = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)

class Categoria(models.Model):
    categoria = models.CharField(max_length=100)


    def __str__(self):
        return self.categoria
    
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
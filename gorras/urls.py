from django.urls import path
from gorras import views

urlpatterns = [
    path('', views.listarGorras, name='lista'),
    path('crear/', views.crearGorra, name='crear'),
    path('eliminar/<int:id>/', views.eliminarGorra, name='eliminar'),
    path('actualizar/<int:id>/', views.actualizarGorra, name='actualizar')
]

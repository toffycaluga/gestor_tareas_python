from django.urls import path
from . import views

app_name = "tareas"

urlpatterns = [
    path("", views.lista_tareas, name="lista"),
    path("nueva/", views.agregar_tarea, name="nueva"),
    path("<int:idx>/", views.detalle_tarea, name="detalle"),
    path("<int:idx>/eliminar/", views.eliminar_tarea, name="eliminar"),
    path("signup/", views.signup, name="signup"),
]

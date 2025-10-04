from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .forms import TaskForm

def _session_key(user):
    # cada usuario guarda sus tareas en su propia clave de sesión
    return f"tasks_user_{user.id}"

def home(request):
    return render(request, "home.html")

def signup(request):
    # si ya está logueado, mándalo al home
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # inicia sesión automáticamente
            messages.success(request, "Registro exitoso. ¡Bienvenido!")
            return redirect("home")  # <- aquí cambiamos la redirección
        else:
            messages.error(request, "Revisa los errores del formulario.")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})
@login_required
def lista_tareas(request):
    key = _session_key(request.user)
    tareas = request.session.get(key, [])
    return render(request, "tareas/lista.html", {"tareas": tareas})

@login_required
def detalle_tarea(request, idx):
    key = _session_key(request.user)
    tareas = request.session.get(key, [])
    # idx corresponde al índice en la lista; valida rango:
    if 0 <= idx < len(tareas):
        tarea = tareas[idx]
    else:
        messages.error(request, "La tarea no existe.")
        return redirect("tareas:lista")
    return render(request, "tareas/detalle.html", {"tarea": tarea, "idx": idx})

@login_required
def agregar_tarea(request):
    key = _session_key(request.user)
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            tareas = request.session.get(key, [])
            tareas.append(
                {
                    "titulo": form.cleaned_data["titulo"],
                    "descripcion": form.cleaned_data.get("descripcion", ""),
                }
            )
            request.session[key] = tareas  # guarda de vuelta
            messages.success(request, "Tarea creada correctamente.")
            return redirect("tareas:lista")
    else:
        form = TaskForm()
    return render(request, "tareas/form.html", {"form": form})

@login_required
def eliminar_tarea(request, idx):
    key = _session_key(request.user)
    tareas = request.session.get(key, [])
    if not (0 <= idx < len(tareas)):
        messages.error(request, "La tarea no existe.")
        return redirect("tareas:lista")

    if request.method == "POST":
        # elimina por índice
        tareas.pop(idx)
        request.session[key] = tareas
        messages.success(request, "Tarea eliminada.")
        return redirect("tareas:lista")

    return render(request, "tareas/confirm_delete.html", {"idx": idx})

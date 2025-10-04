# Gestor de Tareas (Evaluación Módulo)

Aplicación Django simple para gestionar **tareas en memoria por usuario**.  
Cada usuario se autentica con el sistema nativo de Django y sus tareas se almacenan **en la sesión** (`request.session`), sin base de datos para las tareas (solo para usuarios/auth).

## Características

- Registro, inicio y cierre de sesión (`django.contrib.auth`).
- CRUD mínimo de tareas:
  - **Listar** tareas propias
  - **Crear** tarea (título + descripción)
  - **Ver detalle** de una tarea
  - **Eliminar** tarea
- UI con **Bootstrap 5**.
- Vistas protegidas con `login_required`.
- **Aislamiento por usuario**: cada usuario solo ve/gestiona sus tareas.

## Requisitos

- Python 3.10+
- pip / venv

## Instalación

```bash
git clone https://github.com/<tu_usuario>/gestor_tareas.git
cd gestor_tareas
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Migraciones y ejecución
```bash
python manage.py migrate
python manage.py runserver
```
## Estructura del proyecto

```
gestor_tareas/
├─ config/
│  ├─ settings.py
│  ├─ urls.py
│  └─ ...
├─ tareas/
│  ├─ forms.py
│  ├─ urls.py
│  ├─ views.py
│  └─ tests.py
├─ templates/
│  ├─ base.html
│  ├─ home.html
│  ├─ registration/
│  │  ├─ login.html
│  │  └─ logged_out.html
│  └─ tareas/
│     ├─ lista.html
│     ├─ detalle.html
│     ├─ form.html
│     └─ confirm_delete.html
├─ manage.py
├─ requirements.txt
└─ README.md

```

## Uso

1. Regístrate o inicia sesión.

2. En Mis tareas, crea una nueva tarea.

3. Haz clic en una tarea para ver su detalle.

4. En el detalle, puedes eliminar la tarea.

> Las tareas se guardan en memoria (sesión). Si limpias la sesión/cookies, se pierden.

⌨️ con ❤️ porm [Abraham Lillo](https://github.com/toffycalua)
from django import forms

class TaskForm(forms.Form):
    titulo = forms.CharField(
        label="Título",
        max_length=120,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Título de la tarea"})
    )
    descripcion = forms.CharField(
        label="Descripción",
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Descripción"}),
        required=False,
    )

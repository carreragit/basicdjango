from django import forms


class CrearNuevoProyectoForm(forms.Form):
    nombre_proyecto = forms.CharField(
        label='Nombre del Proyecto',
        max_length=100,
        required=True,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese el nombre del proyecto'})
    )
    descripcion_proyecto = forms.CharField(
        label='Descripción del Proyecto',
        required=False,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese la descripción del proyecto'})
    )


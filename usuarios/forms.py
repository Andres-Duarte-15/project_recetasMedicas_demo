from django import forms

class LoginForm(forms.Form):
    rut = forms.CharField(label="RUT", max_length=12)
    password = forms.CharField(label="Contraseña", widget=forms.PasswordInput)
    rol = forms.ChoiceField(
        choices=[
            ('paciente', 'Paciente'),
            ('medico', 'Médico'),
            ('farmaceutico', 'Farmacéutico'),
            ('admin', 'Administrador')
        ]
    )

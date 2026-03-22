from django import forms
from .models import Paciente, Doctor, HoraMedica

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = '__all__'


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = '__all__'


class HoraMedicaForm(forms.ModelForm):
    class Meta:
        model = HoraMedica
        fields = '__all__'
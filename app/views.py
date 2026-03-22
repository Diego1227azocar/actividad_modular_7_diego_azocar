from django.shortcuts import render, redirect, get_object_or_404 
from .models import Paciente, Doctor, HoraMedica
from .forms import PacienteForm, DoctorForm, HoraMedicaForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def pacientes_mayores(request):
    pacientes = Paciente.objects.filter(edad__gte=18)
    return render(request, "app/pacientes_mayores.html", {"pacientes": pacientes})


@login_required
def dashboard(request):
    pacientes = Paciente.objects.all()
    doctores = Doctor.objects.all()
    horas = HoraMedica.objects.all()

    return render(request, 'app/pages/dashboard.html', {
        'pacientes': pacientes,
        'doctores': doctores,
        'horas': horas
    })

# PACIENTES
@login_required
def lista_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'app/pages/pacientes.html', {'pacientes': pacientes})


@login_required
def crear_paciente(request):
    form = PacienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('pacientes')
    return render(request, 'app/components/form.html', {'form': form})


@login_required
def eliminar_paciente(request, id):
    Paciente.objects.get(id=id).delete()
    return redirect('pacientes')


def editar_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)

    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PacienteForm(instance=paciente)

    return render(request, 'app/components/form.html', {
        'form': form,
        'titulo': 'Editar Paciente'
    })


# DOCTORES
@login_required
def lista_doctores(request):
    doctores = Doctor.objects.all()
    return render(request, 'app/pages/doctores.html', {'doctores': doctores})


@login_required
def crear_doctor(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('doctores')
    return render(request, 'app/components/form.html', {'form': form})


@login_required
def eliminar_doctor(request, id):
    Doctor.objects.get(id=id).delete()
    return redirect('doctores')


@login_required
def editar_doctor(request, id):
    doctor = Doctor.objects.get(id=id)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        return redirect('doctores')
    return render(request, 'app/components/form.html', {'form': form})


# HORAS MÉDICAS
@login_required
def lista_horas(request):
    horas = HoraMedica.objects.all()
    return render(request, 'app/pages/horas.html', {'horas': horas})


@login_required
def crear_hora(request):
    form = HoraMedicaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('horas')
    return render(request, 'app/components/form.html', {'form': form})


@login_required
def eliminar_hora(request, id):
    HoraMedica.objects.get(id=id).delete()
    return redirect('horas')


@login_required
def editar_hora(request, id):
    hora = HoraMedica.objects.get(id=id)
    form = HoraMedicaForm(request.POST or None, instance=hora)
    if form.is_valid():
        form.save()
        return redirect('horas')
    return render(request, 'app/components/form.html', {'form': form})



def registro(request):
    form = UserCreationForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request, user)  # lo logea automáticamente
        return redirect('dashboard')

    return render(request, 'app/pages/registro.html', {'form': form})
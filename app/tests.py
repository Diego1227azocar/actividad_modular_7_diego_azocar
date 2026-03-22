from django.test import TestCase
from .models import Paciente, Doctor, HoraMedica
from django.utils import timezone
from django.core.exceptions import ValidationError

class DoctorValidationTest(TestCase):
    def test_doctor_menor_de_edad_no_valido(self):
        doctor = Doctor(nombre="Test", apellido="Menor", edad=15, fecha_nacimiento="2010-01-01", especialidad="General")
        with self.assertRaises(ValidationError):
            doctor.clean()


class PacienteModelTest(TestCase):
    def test_crear_paciente(self):
        paciente = Paciente.objects.create(nombre="Juan", edad=25)
        self.assertEqual(paciente.nombre, "Juan")
        self.assertEqual(paciente.edad, 25)

    def test_paciente_mayor_de_edad(self):
        paciente = Paciente.objects.create(nombre="Ana", edad=20)
        self.assertTrue(paciente.edad >= 18)

    def test_paciente_str(self):
        paciente = Paciente.objects.create(nombre="Pedro", edad=30)
        self.assertEqual(str(paciente), "Pedro")

class DoctorModelTest(TestCase):
    def test_crear_doctor(self):
        doctor = Doctor.objects.create(nombre="Dr. López", especialidad="Cardiología")
        self.assertEqual(doctor.especialidad, "Cardiología")

    def test_doctor_str(self):
        doctor = Doctor.objects.create(nombre="Dr. Pérez", especialidad="Dermatología")
        self.assertEqual(str(doctor), "Dr. Pérez")

class HoraMedicaModelTest(TestCase):
    def test_crear_hora_medica(self):
        paciente = Paciente.objects.create(nombre="Laura", edad=40)
        doctor = Doctor.objects.create(nombre="Dr. Soto", especialidad="Neurología")
        hora = HoraMedica.objects.create(paciente=paciente, doctor=doctor, fecha=timezone.now())
        self.assertEqual(hora.paciente.nombre, "Laura")
        self.assertEqual(hora.doctor.nombre, "Dr. Soto")

    def test_hora_medica_str(self):
        paciente = Paciente.objects.create(nombre="Carlos", edad=50)
        doctor = Doctor.objects.create(nombre="Dr. Ruiz", especialidad="Pediatría")
        hora = HoraMedica.objects.create(paciente=paciente, doctor=doctor, fecha=timezone.now())
        self.assertIn("Carlos", str(hora))
        self.assertIn("Dr. Ruiz", str(hora))
# Proyecto Django Clínica

Aplicación web desarrollada en **Django + PostgreSQL** para la gestión de pacientes, doctores y horas médicas.  
Incluye CRUD completo, validaciones, filtros ORM y diseño con Bootstrap.

---

## 🚀 Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/actividad_modular_7_diego_azocar.git
   cd django-clinica
   ```
  
2. Crear y activar entorno virtual
    ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   source .venv/bin/activate # Linux/Mac
    ```

3. Instalar dependencias
   ```bash
   pip install -r requirements.txt
   ```
   
4. Configurar base de datos PostgreSQL en settings.py:
   ```bash
    DATABASES = {
          'default': {
              'ENGINE': 'django.db.backends.postgresql',
              'NAME': 'clinica_db',
              'USER': 'postgres',
              'PASSWORD': 'tu_password',
              'HOST': 'localhost',
              'PORT': '5432',
          }
      }
   ```
5. Migrar base de datos

   ```bash
    python manage.py migrate
   ```

6. Crear superusuario:
   ```bash
   python manage.py createsuperuser
   ```

7. Ejecutar servidor:
   ```bash
   python manage.py runserver
   ```

## 🧪 Tests
Ejecutar los tests unitarios:
  ```bash
  python manage.py test
  ```

## ✨ Funcionalidades
- CRUD de Pacientes, Doctores y Horas Médicas.
- Validación: los doctores deben ser mayores de 18 años.
- Filtros ORM: pacientes mayores de 18 años.
- Autenticación: login/logout.
- Bootstrap aplicado en tablas, formularios y alertas.



## 👨‍💻 Autor
Diego Azócar – Proyecto Full-Stack Módulo 7

---





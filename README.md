# project_recetasMedicas_demo

## Integrantes

Nicolas Flores Ambul  
Cristóbal Palma Pulgar  
Esteban Ruminot Fuentes  
Fernando Zuñiga Duarte  

## Asignatura

Ingeniería de Software

## Instrucciones de Ejecución
-Hacer git clone al repositorio en un directorio de su preferencia  
-Crear el entorno virtual .venv, se sugiere comando "python -m venv .venv"  
-Instalar requerimientos, se sugiere comando "pip install -r requirements.txt"  
-El sistema tiene configurado una conexión a base de datos por medio de un archivo .env, este archivo no se encuentra en el repositorio ya que corresponde a un archivo de credenciales personales  
-Si crea un archivo .env para se propia base de datos, debe realizar migraciones antes de ejecutar  
--Se sugiere estos comandos en este orden "python manage.py makemigrations" -> "python manage.py migrate"  
-Una vez hecha las migraciones, puede ejecutar por medio de "python manage.py runserver"  

Nota adicional, al ejecutar comando puede cambiar "python" por "py", se ejecutan de la mismo forma
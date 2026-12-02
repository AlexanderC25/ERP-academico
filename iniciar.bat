@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
 echo Primero crea el entorno virtual e instala las dependencias segun README.md.
 pause
 exit /b 1
)
if not exist ".env" copy ".env.example" ".env" >nul
".venv\Scripts\python.exe" manage.py migrate || goto error
".venv\Scripts\python.exe" -c "import os; os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings'); import django; django.setup(); from panaderia.mongo import get_database; get_database()" || goto error
start "" "http://127.0.0.1:8000/"
".venv\Scripts\python.exe" manage.py runserver
exit /b %errorlevel%
:error
echo Revisa que MongoDB este iniciado y la configuracion sea correcta.
pause
exit /b 1

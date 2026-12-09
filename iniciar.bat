@echo off
setlocal
cd /d "%~dp0"
title PanApp - Bakehouse y Co.
echo ========================================
echo       PANAPP - BAKEHOUSE Y CO.
echo ========================================
echo [1] MongoDB local (sin Internet)
echo [2] MongoDB Atlas (nube)
echo [3] Salir
choice /C 123 /N /M "Seleccione una opcion: "
if errorlevel 3 exit /b 0
if errorlevel 2 (set "MONGODB_MODE=atlas") else (set "MONGODB_MODE=local")
if "%MONGODB_MODE%"=="local" set "MONGODB_DATABASE=panapp"
if not exist "manage.py" goto error
if not exist ".env" copy ".env.example" ".env" >nul
if not exist ".env" goto error
if exist ".venv\Scripts\python.exe" goto deps
py -3.12 -c "import sys" >nul 2>&1
if not errorlevel 1 goto createvenv
python -c "import sys; assert sys.version_info >= (3,10)" >nul 2>&1
if not errorlevel 1 goto createpython
echo Instalando Python 3.12. Se necesita Internet.
winget install --id Python.Python.3.12 --exact --accept-package-agreements --accept-source-agreements
if errorlevel 1 goto error
if exist "%LocalAppData%\Programs\Python\Python312\python.exe" (
  "%LocalAppData%\Programs\Python\Python312\python.exe" -m venv .venv
  if errorlevel 1 goto error
  goto deps
)
echo Python instalado. Cierra esta ventana y vuelve a abrir iniciar.bat.
pause
exit /b 0
:createvenv
py -3.12 -m venv .venv || goto error
goto deps
:createpython
python -m venv .venv || goto error
:deps
".venv\Scripts\python.exe" -c "import django,pymongo,dotenv; assert django.VERSION[:2] == (5,2)" >nul 2>&1
if not errorlevel 1 goto mongo
echo Instalando dependencias de PanApp...
".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto error
:mongo
if "%MONGODB_MODE%"=="atlas" goto atlas
sc query MongoDB >nul 2>&1
if not errorlevel 1 goto service
echo Instalando MongoDB Community Server. Se necesita Internet.
winget install --id MongoDB.Server --exact --accept-package-agreements --accept-source-agreements || goto error
:service
powershell -NoProfile -Command "$s=Get-Service MongoDB -ErrorAction Stop; if ($s.Status -ne 'Running') { Start-Service MongoDB -ErrorAction Stop }" || goto mongoerror
".venv\Scripts\python.exe" -c "from pymongo import MongoClient; MongoClient('mongodb://127.0.0.1:27017',serverSelectionTimeoutMS=15000).admin.command('ping')" || goto mongoerror
".venv\Scripts\python.exe" manage.py migrate || goto error
if exist ".venv\panapp-demo-ready" goto launch
".venv\Scripts\python.exe" cargar_demo.py || goto error
type nul > ".venv\panapp-demo-ready"
:launch
start "" powershell -NoProfile -WindowStyle Hidden -Command "$u='http://127.0.0.1:8000/'; for($i=0;$i -lt 30;$i++){try{Invoke-WebRequest -Uri $u -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop | Out-Null; Start-Process $u; break}catch{Start-Sleep -Seconds 1}}"
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000 --noreload
if errorlevel 1 goto error
exit /b 0
:atlas
echo Comprobando conexion a MongoDB Atlas...
".venv\Scripts\python.exe" -c "import os; os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings'); import django; django.setup(); from panaderia.mongo import mongo_status; ok,msg=mongo_status(); print(msg); raise SystemExit(0 if ok else 1)" || goto atlaserror
".venv\Scripts\python.exe" manage.py migrate || goto error
goto launch
:atlaserror
echo Revisa MONGODB_URI en .env, Internet, IP autorizada y usuario de Atlas.
goto error
:mongoerror
echo MongoDB no esta disponible. Comprueba el servicio MongoDB en services.msc.
echo Configura su inicio automatico. Si esta detenido, puede requerir permisos de administrador.
:error
echo No se pudo iniciar PanApp. Revisa los mensajes anteriores.
echo Para instalar requisitos necesitas Internet, WinGet y posiblemente permisos de administrador.
pause
exit /b 1

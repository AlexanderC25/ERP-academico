@echo off
setlocal
cd /d "%~dp0"
title PanApp - Bakehouse y Co.
set "MONGODB_MODE=local"
set "MONGODB_DATABASE=panapp"
if not exist ".venv\Scripts\python.exe" goto missing
if not exist "manage.py" goto missing
if not exist ".env" copy ".env.example" ".env" >nul
powershell -NoProfile -Command "if ((Get-Service MongoDB -ErrorAction Stop).Status -ne 'Running') { Start-Service MongoDB -ErrorAction Stop }" || goto mongoerror
".venv\Scripts\python.exe" -c "from pymongo import MongoClient; MongoClient('mongodb://127.0.0.1:27017',serverSelectionTimeoutMS=5000).admin.command('ping')" || goto mongoerror
".venv\Scripts\python.exe" manage.py migrate || goto error
start "" powershell -NoProfile -WindowStyle Hidden -Command "$u='http://127.0.0.1:8000/'; for($i=0;$i -lt 30;$i++){try{Invoke-WebRequest -Uri $u -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop | Out-Null; Start-Process $u; break}catch{Start-Sleep -Seconds 1}}"
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000 --noreload
if errorlevel 1 goto error
exit /b 0
:missing
echo Coloca este archivo junto a manage.py y configura el entorno .venv segun README.md.
goto error
:mongoerror
echo MongoDB no esta disponible. Revisa el servicio MongoDB en services.msc.
echo Si esta detenido, iniciarlo puede requerir permisos de administrador.
:error
echo No se pudo iniciar PanApp. Revisa los mensajes anteriores.
pause
exit /b 1

@echo off
chcp 65001 >nul
echo 🌐 Iniciando servidor local para Plan Futuro...
echo.

REM Obtiene la IP local
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /C:"IPv4"') do (
    set LOCAL_IP=%%a
    set LOCAL_IP=!LOCAL_IP: =!
    goto :found_ip
)

:found_ip
if "%LOCAL_IP%"=="" set LOCAL_IP=127.0.0.1

echo 📱 Para acceder desde tu celular: http://%LOCAL_IP%:8000
echo 💻 Para acceder desde esta computadora: http://localhost:8000
echo.
echo 📋 Instrucciones:
echo 1. Asegúrate de que tu celular y computadora estén en la misma red WiFi
echo 2. Abre el navegador en tu celular
echo 3. Ve a la URL mostrada arriba
echo 4. Para detener el servidor, presiona Ctrl+C
echo.

REM Inicia el servidor Python
python -m http.server 8000 
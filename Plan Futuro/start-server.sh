#!/bin/bash

# Script para iniciar servidor local en macOS/Linux
echo "🌐 Iniciando servidor local para Plan Futuro..."

# Obtiene la IP local
LOCAL_IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1)

# Si no encuentra IP, usa localhost
if [ -z "$LOCAL_IP" ]; then
    LOCAL_IP="127.0.0.1"
fi

echo "📱 Para acceder desde tu celular: http://$LOCAL_IP:8000"
echo "💻 Para acceder desde esta computadora: http://localhost:8000"
echo ""
echo "📋 Instrucciones:"
echo "1. Asegúrate de que tu celular y computadora estén en la misma red WiFi"
echo "2. Abre el navegador en tu celular"
echo "3. Ve a la URL mostrada arriba"
echo "4. Para detener el servidor, presiona Ctrl+C"
echo ""

# Inicia el servidor Python
python3 -m http.server 8000 
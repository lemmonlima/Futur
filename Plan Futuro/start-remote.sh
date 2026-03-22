#!/bin/bash

echo "🚀 Iniciando Plan Futuro para acceso remoto..."
echo "================================================"

# Cambiar al directorio del script
cd "$(dirname "$0")"

# Función para limpiar procesos al salir
cleanup() {
    echo ""
    echo "🛑 Deteniendo servicios..."
    pkill -f "python3 start-server.py"
    pkill -f "ngrok http 8000"
    echo "✅ Servicios detenidos"
    exit 0
}

# Capturar Ctrl+C para limpiar
trap cleanup SIGINT

# Iniciar servidor Python en background
echo "📡 Iniciando servidor local..."
python3 start-server.py &
SERVER_PID=$!

# Esperar un momento para que el servidor inicie
sleep 2

# Verificar que el servidor esté corriendo
if ! kill -0 $SERVER_PID 2>/dev/null; then
    echo "❌ Error: No se pudo iniciar el servidor"
    exit 1
fi

echo "✅ Servidor local iniciado en puerto 8000"

# Iniciar ngrok
echo "🌐 Iniciando túnel ngrok..."
ngrok http 8000 &
NGROK_PID=$!

# Esperar a que ngrok se conecte
sleep 3

# Obtener la URL pública
echo ""
echo "🔍 Obteniendo URL pública..."
sleep 2

PUBLIC_URL=$(curl -s http://localhost:4040/api/tunnels | python3 -c "
import json, sys
data = json.load(sys.stdin)
if data['tunnels']:
    print(data['tunnels'][0]['public_url'])
else:
    print('ERROR')
")

if [ "$PUBLIC_URL" = "ERROR" ]; then
    echo "❌ Error: No se pudo obtener la URL de ngrok"
    cleanup
fi

echo ""
echo "🎉 ¡LISTO! Tu proyecto está disponible en:"
echo "================================================"
echo "📱 URL para celular/dispositivos:"
echo "   $PUBLIC_URL"
echo ""
echo "💻 URL local (solo desde esta computadora):"
echo "   http://localhost:8000"
echo ""
echo "📋 Instrucciones:"
echo "1. Copia la URL de arriba en tu celular"
echo "2. Funciona desde cualquier lugar del mundo"
echo "3. Para detener, presiona Ctrl+C"
echo "================================================"

# Mantener el script corriendo
wait 
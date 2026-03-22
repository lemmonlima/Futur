#!/bin/bash

echo "🔄 Actualizando Plan Futuro en Netlify..."
echo "=========================================="

# Cambiar al directorio del proyecto
cd "$(dirname "$0")"

# Limpiar carpeta de despliegue anterior
rm -rf plan-futuro-deploy

# Crear nueva carpeta de despliegue
mkdir plan-futuro-deploy

# Copiar archivos actualizados
echo "📁 Copiando archivos actualizados..."
cp index.html plan-futuro-deploy/
cp -r UniLeipzig MLUHalle HTWK FUBerlin "Universität Bonn" LMU plan-futuro-deploy/

# Verificar que se copiaron correctamente
echo "✅ Archivos copiados:"
ls -la plan-futuro-deploy/

echo ""
echo "🎯 Próximos pasos:"
echo "1. Abre la carpeta 'plan-futuro-deploy'"
echo "2. Arrastra toda la carpeta a Netlify"
echo "3. ¡Listo! Tu sitio se actualizará"
echo ""
echo "💡 Para abrir la carpeta automáticamente:"
echo "   open plan-futuro-deploy"
echo ""

# Preguntar si quiere abrir la carpeta
read -p "¿Quieres abrir la carpeta ahora? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    open plan-futuro-deploy
fi

echo "✅ ¡Proceso completado!" 
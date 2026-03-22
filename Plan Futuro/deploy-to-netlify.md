# 🚀 Desplegar Plan Futuro en Netlify (Gratis)

## ¿Por qué Netlify?
- ✅ **Siempre disponible** - No depende de tu computadora
- ✅ **Gratis** - Hasta 100GB de transferencia/mes
- ✅ **Fácil** - Solo arrastrar y soltar archivos
- ✅ **HTTPS automático** - Conexión segura

## Pasos para desplegar:

### 1. Preparar archivos
```bash
# Crear carpeta para el despliegue
mkdir plan-futuro-deploy
cd plan-futuro-deploy

# Copiar solo los archivos necesarios
cp -r ../index.html ./
cp -r ../UniLeipzig ./
cp -r ../MLUHalle ./
cp -r ../HTWK ./
cp -r ../FUBerlin ./
```

### 2. Subir a Netlify
1. Ve a: https://app.netlify.com/
2. Crea cuenta gratuita
3. Arrastra la carpeta `plan-futuro-deploy` al área de "Drag and drop your site output folder here"
4. ¡Listo! Te dará una URL como: `https://tu-proyecto-123.netlify.app`

### 3. URL personalizada (Opcional)
- En Netlify: Site settings → Domain management
- Puedes usar: `plan-futuro.netlify.app` (si está disponible)

## Ventajas:
- 🌍 **Acceso desde cualquier lugar** - Sin importar tu computadora
- 📱 **Funciona en celulares** - Responsive design
- 🔒 **HTTPS automático** - Conexión segura
- ⚡ **CDN global** - Carga rápida en todo el mundo

## Desventajas:
- ❌ **No es dinámico** - No puedes cambiar datos en tiempo real
- ❌ **Solo archivos estáticos** - No servidor Python

¿Quieres que te ayude a preparar los archivos para el despliegue? 
# 📱 Acceso Móvil a Plan Futuro

## 🚀 Opciones para acceder desde tu celular

### **Opción 1: Servidor Local (Recomendado)**

#### En macOS/Linux:
```bash
# Opción A: Usar el script Python
python3 start-server.py

# Opción B: Usar el script bash
chmod +x start-server.sh
./start-server.sh

# Opción C: Comando directo
python3 -m http.server 8000
```

#### En Windows:
```cmd
# Opción A: Usar el script Python
python start-server.py

# Opción B: Usar el archivo batch
start-server.bat

# Opción C: Comando directo
python -m http.server 8000
```

#### Pasos:
1. **Abre la Terminal/CMD** en la carpeta `Plan Futuro`
2. **Ejecuta uno de los comandos** de arriba
3. **Copia la URL** que aparece (ej: `http://192.168.1.100:8000`)
4. **Abre el navegador** en tu celular
5. **Pega la URL** y navega

---

### **Opción 2: Servidor con Live Reload**

Si quieres que la página se actualice automáticamente:

```bash
# Instalar live-server globalmente
npm install -g live-server

# Iniciar con live-server
live-server --port=8000 --host=0.0.0.0
```

---

### **Opción 3: Usando Python SimpleHTTPServer**

```bash
# Navega a la carpeta
cd "Plan Futuro"

# Inicia el servidor
python -m http.server 8000
```

---

### **Opción 4: Usando Node.js**

```bash
# Instalar serve globalmente
npm install -g serve

# Iniciar servidor
serve -p 8000
```

---

## 📋 Requisitos

### **En tu computadora:**
- ✅ Python 3.x instalado
- ✅ Terminal/CMD abierta en la carpeta correcta
- ✅ Conexión WiFi activa

### **En tu celular:**
- ✅ Conexión WiFi (misma red que la computadora)
- ✅ Navegador web (Chrome, Safari, Firefox, etc.)

---

## 🔧 Solución de Problemas

### **"No puedo acceder desde el celular"**
- ✅ Verifica que ambos dispositivos estén en la misma red WiFi
- ✅ Asegúrate de usar la IP correcta (no localhost)
- ✅ Revisa que el firewall no bloquee el puerto 8000

### **"El servidor no inicia"**
- ✅ Verifica que Python esté instalado: `python --version`
- ✅ Asegúrate de estar en la carpeta correcta
- ✅ Prueba con un puerto diferente: `python -m http.server 8080`

### **"La página no carga completamente"**
- ✅ Verifica que todos los archivos estén en la carpeta
- ✅ Revisa la consola del navegador para errores
- ✅ Intenta recargar la página

---

## 📱 Optimización para Móvil

El sitio ya está optimizado para móviles con:
- ✅ Diseño responsive
- ✅ Meta viewport configurado
- ✅ Tamaños de fuente adaptables
- ✅ Botones táctiles optimizados

---

## 🌐 URLs de Acceso

Una vez iniciado el servidor, podrás acceder a:

- **Página principal:** `http://[IP]:8000/`
- **FU Berlin:** `http://[IP]:8000/FUBerlin/`
- **Uni Leipzig:** `http://[IP]:8000/UniLeipzig/`
- **HTWK Leipzig:** `http://[IP]:8000/HTWK/`
- **MLU Halle:** `http://[IP]:8000/MLUHalle/`

---

## 🛑 Detener el Servidor

Para detener el servidor, presiona `Ctrl+C` en la terminal.

---

## 💡 Consejos Adicionales

1. **Guarda la URL** en los favoritos de tu celular
2. **Usa el modo escritorio** en el navegador móvil para mejor experiencia
3. **Gira la pantalla** horizontalmente para ver más contenido
4. **Actualiza la página** si hay cambios en los archivos 
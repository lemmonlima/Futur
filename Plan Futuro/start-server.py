#!/usr/bin/env python3
"""
Servidor local para acceder a Plan Futuro desde el celular
"""

import http.server
import socketserver
import socket
import webbrowser
import os
from pathlib import Path

def get_local_ip():
    """Obtiene la IP local de la máquina"""
    try:
        # Conecta a un servidor externo para obtener la IP local
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def main():
    # Puerto para el servidor
    PORT = 8000
    
    # Obtiene la IP local
    local_ip = get_local_ip()
    
    # Cambia al directorio del script
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Configura el servidor
    Handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("=" * 60)
        print("🌐 SERVIDOR LOCAL INICIADO")
        print("=" * 60)
        print(f"📱 Para acceder desde tu celular:")
        print(f"   http://{local_ip}:{PORT}")
        print()
        print(f"💻 Para acceder desde esta computadora:")
        print(f"   http://localhost:{PORT}")
        print()
        print("📋 Instrucciones:")
        print("1. Asegúrate de que tu celular y computadora estén en la misma red WiFi")
        print("2. Abre el navegador en tu celular")
        print("3. Ve a la URL mostrada arriba")
        print("4. Para detener el servidor, presiona Ctrl+C")
        print("=" * 60)
        
        # Abre el navegador automáticamente
        try:
            webbrowser.open(f"http://localhost:{PORT}")
        except:
            pass
        
        # Inicia el servidor
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Servidor detenido")

if __name__ == "__main__":
    main() 
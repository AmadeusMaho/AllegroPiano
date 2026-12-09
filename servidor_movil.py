"""Sirve cascada.html por HTTPS en tu red Wi-Fi para abrirla desde el móvil.

Uso:  python servidor_movil.py
Luego abre en el móvil (conectado al mismo Wi-Fi) la dirección https://... que se muestra.

El navegador solo deja usar el micrófono en páginas https, por eso hace falta un
certificado. Este es "autofirmado": el móvil avisará de que la conexión no es
privada; es normal en tu propia red. Pulsa "Configuración avanzada" > "Continuar".
Solo se sirve cascada.html: el resto de la carpeta no es accesible.
"""
import http.server
import os
import shutil
import socket
import ssl
import subprocess
import sys

PUERTO = 8443
CARPETA = os.path.dirname(os.path.abspath(__file__))
PAGINA = os.path.join(CARPETA, "index.html")
CERT_DIR = os.path.join(CARPETA, ".certificado")
CERT = os.path.join(CERT_DIR, "cert.pem")
KEY = os.path.join(CERT_DIR, "key.pem")


def ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.168.0.1", 9))  # no envía nada; solo elige la interfaz de la red local
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def buscar_openssl():
    encontrado = shutil.which("openssl")
    if encontrado:
        return encontrado
    for ruta in (r"C:\Program Files\Git\usr\bin\openssl.exe", r"C:\Program Files\Git\mingw64\bin\openssl.exe"):
        if os.path.exists(ruta):
            return ruta
    return None


def crear_certificado(ip):
    openssl = buscar_openssl()
    if not openssl:
        sys.exit("No encuentro openssl (viene con Git para Windows). Instálalo o crea .certificado/cert.pem y key.pem.")
    os.makedirs(CERT_DIR, exist_ok=True)
    subprocess.run([openssl, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "825",
                    "-keyout", KEY, "-out", CERT, "-subj", "/CN=Cascada (red local)",
                    "-addext", f"subjectAltName=IP:{ip},IP:127.0.0.1,DNS:localhost"],
                   check=True, capture_output=True)


class SoloCascada(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        ruta = self.path.split("?")[0]
        if ruta not in ("/", "/index.html"):
            self.send_error(404)
            return
        with open(PAGINA, "rb") as f:
            datos = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(datos)

    def log_message(self, fmt, *args):
        print(f"  {self.client_address[0]}  {fmt % args}")


def main():
    ip = ip_local()
    if not (os.path.exists(CERT) and os.path.exists(KEY)):
        crear_certificado(ip)
    servidor = http.server.ThreadingHTTPServer(("0.0.0.0", PUERTO), SoloCascada)
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(CERT, KEY)
    servidor.socket = ctx.wrap_socket(servidor.socket, server_side=True)
    print("Cascada lista. Abre en el móvil (mismo Wi-Fi):")
    print(f"   https://{ip}:{PUERTO}")
    print("Si avisa de conexión no privada: Configuración avanzada > Continuar.")
    print("Ctrl+C para parar.")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

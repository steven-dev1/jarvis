"""Uso: python jarvis.py (voz)  |  python jarvis.py --texto (teclado)."""
import os
import sys

import acciones
import cerebro


def banner():
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "banner.txt")
    try:
        with open(ruta, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return "J A R V I S"


def responder(texto):
    return acciones.ejecutar(texto) or cerebro.preguntar(texto)


def modo_texto():
    print("Escribe tu orden ('salir' para terminar).")
    while (texto := input("> ").strip()).lower() != "salir":
        if texto:
            print(responder(texto))


def modo_voz():
    print(banner(), flush=True)
    print("Cargando...", flush=True)
    import voz
    print("Di 'Jarvis' y tu orden. Ctrl+C para salir.", flush=True)
    while True:
        texto = voz.esperar_activacion()
        if not texto:
            voz.hablar("Dime.")
            texto = voz.escuchar()
        if not texto:
            continue
        print("Tú:", texto)
        respuesta = responder(texto)
        print("Jarvis:", respuesta)
        voz.hablar(respuesta)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        modo_texto() if "--texto" in sys.argv else modo_voz()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta luego.")

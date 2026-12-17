"""Uso: python jarvis.py (voz)  |  python jarvis.py --texto (teclado)."""
import sys

import acciones
import cerebro


def responder(texto):
    return acciones.ejecutar(texto) or cerebro.preguntar(texto)


def modo_texto():
    print("Escribe tu orden ('salir' para terminar).")
    while (texto := input("> ").strip()).lower() != "salir":
        if texto:
            print(responder(texto))


def modo_voz():
    import voz
    print("Di 'Hey Jarvis'. Ctrl+C para salir.")
    while True:
        voz.esperar_activacion()
        voz.hablar("Dime.")
        texto = voz.escuchar()
        if not texto:
            continue
        print("Tú:", texto)
        respuesta = responder(texto)
        print("Jarvis:", respuesta)
        voz.hablar(respuesta)


if __name__ == "__main__":
    try:
        modo_texto() if "--texto" in sys.argv else modo_voz()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta luego.")

"""Órdenes que se resuelven sin usar el modelo de IA."""
import datetime
import os
import re
import subprocess
import unicodedata

from config import PROCESOS, PROGRAMAS


def normalizar(texto):
    sin_tildes = unicodedata.normalize("NFD", texto.lower())
    sin_tildes = "".join(c for c in sin_tildes if unicodedata.category(c) != "Mn")
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", sin_tildes).split())


def _tecla(nombre, veces=1):
    import pyautogui
    pyautogui.press(nombre, presses=veces)


def ejecutar(texto):
    """Devuelve la respuesta si era una orden, o None para preguntar al modelo."""
    orden = normalizar(texto)
    orden = re.sub(r"^(hey |oye )?jarvis ", "", orden)
    orden = re.sub(r" por favor$", "", orden)

    abrir = re.fullmatch(r"(?:abre|abrir) (?:el |la )?(.+)", orden)
    if abrir and abrir[1] in PROGRAMAS:
        os.startfile(PROGRAMAS[abrir[1]])
        return f"Abriendo {abrir[1]}."
    cerrar = re.fullmatch(r"(?:cierra|cerrar|cierre) (?:el |la )?(.+)", orden)
    if cerrar and cerrar[1] in PROCESOS:
        comando = ["taskkill", "/IM", PROCESOS[cerrar[1]]]
        if cerrar[1] == "calculadora":
            comando.append("/F")  # no hay nada que guardar
        if subprocess.run(comando, capture_output=True).returncode == 0:
            return f"Cerrando {cerrar[1]}."
        return f"No pude cerrar {cerrar[1]}. Quizá no está abierto."
    if re.fullmatch(r"sube (el )?volumen", orden):
        _tecla("volumeup", 5)
        return "Subiendo el volumen."
    if re.fullmatch(r"baja (el )?volumen", orden):
        _tecla("volumedown", 5)
        return "Bajando el volumen."
    if re.fullmatch(r"(pausa|pausar|reproduce|continua)( la musica)?", orden):
        _tecla("playpause")
        return "Hecho."
    if re.fullmatch(r"siguiente( cancion)?", orden):
        _tecla("nexttrack")
        return "Siguiente canción."
    if orden in ("que hora es", "dime la hora"):
        return datetime.datetime.now().strftime("Son las %H:%M.")
    return None

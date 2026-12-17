"""Ajustes de Jarvis. Cambia aquí lo que necesites."""

LM_STUDIO_URL = "http://localhost:1234/v1"
MODELO_WHISPER = "small"      # "base" es más rápido, "small" entiende mejor
UMBRAL_ACTIVACION = 0.5       # súbelo si se activa solo, bájalo si no te oye
SEGUNDOS_ORDEN = 5            # cuánto escucha después de "Hey Jarvis"

# Nombre que dices -> lo que abre Windows
PROGRAMAS = {
    "bloc de notas": "notepad",
    "calculadora": "calc",
    "explorador": "explorer",
    "navegador": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "spotify": "spotify:",
    "steam": "steam:",
}

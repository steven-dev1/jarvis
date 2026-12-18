"""Ajustes de Jarvis. Cambia aquí lo que necesites."""

LM_STUDIO_URL = "http://localhost:1234/v1"
MODELO_WHISPER = "small"      # "base" es más rápido, "small" entiende mejor
UMBRAL_VOZ = 2500             # volumen para considerar que estás hablando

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

# Lo que Jarvis puede cerrar -> nombre del proceso en Windows
PROCESOS = {
    "bloc de notas": "notepad.exe",
    "calculadora": "CalculatorApp.exe",
    "spotify": "Spotify.exe",
    "steam": "steam.exe",
}

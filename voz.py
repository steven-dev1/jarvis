"""Micrófono, transcripción y voz. Se activa al oír 'Jarvis'."""
import re
from collections import deque

import numpy as np
import pyttsx3
import sounddevice as sd
from faster_whisper import WhisperModel

from config import MODELO_WHISPER, UMBRAL_VOZ

FRECUENCIA = 16000
BLOQUE = 1600  # 0,1 s
NOMBRE = re.compile(r"\b(jarvis|yarvis|yarbis|jarbis|charvis|harvis)\b", re.I)

whisper = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")


def _grabar_frase(espera=None, maximo=8):
    """Espera a que alguien hable y graba hasta que haya 1 s de silencio."""
    previo, frase, silencio, esperado = deque(maxlen=5), [], 0, 0
    with sd.InputStream(samplerate=FRECUENCIA, channels=1, dtype="int16",
                        blocksize=BLOQUE) as microfono:
        while True:
            audio = microfono.read(BLOQUE)[0][:, 0].copy()
            hay_voz = np.abs(audio.astype(int)).max() >= UMBRAL_VOZ
            if not frase:
                previo.append(audio)
                if hay_voz:
                    frase = list(previo)
                else:
                    esperado += 1
                    if espera and esperado >= espera * 10:
                        return None
                continue
            frase.append(audio)
            silencio = 0 if hay_voz else silencio + 1
            if silencio >= 10 or len(frase) >= maximo * 10:
                return np.concatenate(frase).astype("float32") / 32768


def _transcribir(audio):
    if audio is None:
        return ""
    partes, _ = whisper.transcribe(audio, language="es", vad_filter=True,
                                   initial_prompt="Jarvis, abre la calculadora.")
    return " ".join(p.text for p in partes).strip()


def esperar_activacion():
    """Devuelve lo dicho después de 'Jarvis' (puede ser una cadena vacía)."""
    while True:
        texto = _transcribir(_grabar_frase())
        if texto:
            print("(oí:", texto + ")", flush=True)
        nombre = NOMBRE.search(texto)
        if nombre:
            return texto[nombre.end():].strip(" ,.!¡?¿")


def escuchar():
    return _transcribir(_grabar_frase(espera=6))


def hablar(texto):
    motor = pyttsx3.init()
    for v in motor.getProperty("voices"):
        if "spanish" in v.name.lower() or "es-" in v.id.lower():
            motor.setProperty("voice", v.id)
            break
    motor.say(texto)
    motor.runAndWait()

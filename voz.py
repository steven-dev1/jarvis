"""Micrófono, palabra de activación, transcripción y voz."""
import numpy as np
import openwakeword
import pyttsx3
import sounddevice as sd
from faster_whisper import WhisperModel
from openwakeword.model import Model

from config import MODELO_WHISPER, SEGUNDOS_ORDEN, UMBRAL_ACTIVACION

FRECUENCIA = 16000
BLOQUE = 1280

openwakeword.utils.download_models(["hey_jarvis"])
detector = Model(wakeword_models=["hey_jarvis"], inference_framework="onnx")
whisper = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")


def esperar_activacion():
    detector.reset()
    with sd.InputStream(samplerate=FRECUENCIA, channels=1, dtype="int16",
                        blocksize=BLOQUE) as microfono:
        while True:
            audio, _ = microfono.read(BLOQUE)
            if max(detector.predict(audio[:, 0]).values()) >= UMBRAL_ACTIVACION:
                return


def escuchar():
    audio = sd.rec(SEGUNDOS_ORDEN * FRECUENCIA, samplerate=FRECUENCIA,
                   channels=1, dtype="float32")
    sd.wait()
    partes, _ = whisper.transcribe(np.squeeze(audio), language="es", vad_filter=True)
    return " ".join(p.text for p in partes).strip()


def hablar(texto):
    motor = pyttsx3.init()
    for v in motor.getProperty("voices"):
        if "spanish" in v.name.lower() or "es-" in v.id.lower() or "ES-" in v.id:
            motor.setProperty("voice", v.id)
            break
    motor.say(texto)
    motor.runAndWait()

"""Conversación con el modelo que corre en LM Studio."""
import re

import requests

from config import LM_STUDIO_URL

SISTEMA = ("Eres Jarvis, un asistente en el PC del usuario. Responde en español, "
           "en una o dos frases, sin formato. No puedes ejecutar acciones: "
           "si te piden una, di que aún no sabes hacerla. /no_think")
historial = []


def preguntar(texto):
    try:
        modelos = requests.get(f"{LM_STUDIO_URL}/models", timeout=5).json()["data"]
        mensajes = [{"role": "system", "content": SISTEMA}, *historial,
                    {"role": "user", "content": texto}]
        r = requests.post(f"{LM_STUDIO_URL}/chat/completions",
                          json={"model": modelos[0]["id"], "messages": mensajes},
                          timeout=120)
        r.raise_for_status()
        respuesta = r.json()["choices"][0]["message"]["content"]
    except (requests.RequestException, KeyError, IndexError, ValueError):
        return "No pude hablar con LM Studio. Revisa que el servidor esté encendido."
    respuesta = re.sub(r"<think>.*?</think>", "", respuesta, flags=re.S).strip()
    historial.extend([{"role": "user", "content": texto},
                      {"role": "assistant", "content": respuesta}])
    del historial[:-10]
    return respuesta

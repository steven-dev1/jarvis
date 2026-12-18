# jarvis

Asistente de voz local para Windows, en español.

## Instalación

1. Instala Python 3.11 (marca "Add python.exe to PATH").
2. Instala LM Studio, descarga un modelo (Qwen3 8B Q4 con 8 GB de gráfica,
   uno de 3B o 4B con 4 GB), selecciona el motor Vulkan y enciende el
   servidor local (puerto 1234).
3. En PowerShell, dentro de esta carpeta:

       py -3.11 -m venv .venv
       .venv\Scripts\python -m pip install -r requirements.txt

## Uso

    .venv\Scripts\python jarvis.py --texto    (prueba con teclado)
    .venv\Scripts\python jarvis.py            (con voz: di "Jarvis, abre la calculadora")

La primera vez con voz descarga los modelos (necesita internet).

## Órdenes

abre (bloc de notas, calculadora, explorador, navegador, youtube, spotify, steam),
cierra (bloc de notas, calculadora, spotify, steam),
sube/baja el volumen, pausa, siguiente canción, qué hora es.
Lo demás lo responde el modelo. Ajustes en `config.py`.

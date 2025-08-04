from whisper import load_model
import torch

def transcribir_audio(ruta_audio):
    modelo = load_model("base")  # Cargar el modelo base de Whisper
    resultado = modelo.transcribe(ruta_audio)
    return resultado['text']  # Devolver el texto transcrito
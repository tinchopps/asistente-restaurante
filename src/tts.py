from gtts import gTTS
import os

def convertir_texto_a_voz(texto, archivo_salida='respuesta.mp3', idioma='es'):
    tts = gTTS(text=texto, lang=idioma)
    tts.save(archivo_salida)
    return archivo_salida
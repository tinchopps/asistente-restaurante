import os
import tempfile
from stt import transcribir_audio
from tts import convertir_texto_a_voz

def reproducir_audio(archivo):
    # Usa mpg123 o similar para reproducir el mp3
    os.system(f'mpg123 "{archivo}"')


class FlujoConversacional:
    def __init__(self, modo_voz=True):
        self.pedido = {}
        self.modo_voz = modo_voz

    def hablar_y_escuchar(self, texto_pregunta):
        if self.modo_voz:
            archivo_temp = tempfile.NamedTemporaryFile(suffix='.mp3', delete=False)
            convertir_texto_a_voz(texto_pregunta, archivo_temp.name)
            reproducir_audio(archivo_temp.name)
            archivo_temp.close()
            print("[Habla ahora y presiona Enter cuando termines de grabar]")
            os.system('arecord -d 5 -f cd respuesta.wav')
            texto = transcribir_audio('respuesta.wav')
            print(f"[Transcripción]: {texto}")
            return texto
        else:
            return input(f"[MODO TEXTO] {texto_pregunta}\n> ")

    def iniciar_flujo(self):
        self.preguntar_retiro_o_envio()

    def preguntar_retiro_o_envio(self):
        respuesta = self.hablar_y_escuchar("¿Retiro o envío a domicilio? Puedes decir 'retirar' o 'enviar'.")
        if respuesta and "enviar" in respuesta.lower():
            self.pedir_direccion()
        elif respuesta and "retirar" in respuesta.lower():
            self.pedir_productos()
        else:
            self.hablar_y_escuchar("Respuesta no válida. Intenta de nuevo.")
            self.preguntar_retiro_o_envio()

    def pedir_direccion(self):
        direccion = self.hablar_y_escuchar("Por favor, proporciona tu dirección.")
        self.pedido['direccion'] = direccion
        self.pedir_productos()

    def pedir_productos(self):
        productos = self.hablar_y_escuchar("¿Qué productos deseas pedir? Puedes decir varios, separados por una pausa.")
        self.pedido['productos'] = [producto.strip() for producto in productos.split(',')]
        self.pedir_forma_pago()

    def pedir_forma_pago(self):
        forma_pago = self.hablar_y_escuchar("¿Cuál es tu forma de pago? Puedes decir 'efectivo' o 'tarjeta'.")
        self.pedido['forma_pago'] = forma_pago
        self.simular_enviar_pedido()

    def simular_enviar_pedido(self):
        resumen = f"Simulando el envío del pedido. Detalles: {self.pedido}"
        if self.modo_voz:
            convertir_texto_a_voz(resumen, 'resumen.mp3')
            reproducir_audio('resumen.mp3')
        print("Simulando el envío del pedido...")
        print("Detalles del pedido:")
        print(self.pedido)
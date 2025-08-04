# Asistente Conversacional para Restaurantes

Este proyecto es un asistente conversacional diseñado para tomar pedidos en restaurantes mediante voz. Utiliza tecnologías de código abierto para la transcripción de voz a texto y la conversión de texto a voz, permitiendo una experiencia completamente gratuita y local.

## Estructura del Proyecto

El proyecto tiene la siguiente estructura de archivos:

```
asistente-restaurante
├── src
│   ├── main.py          # Punto de entrada de la aplicación
│   ├── stt.py           # Implementación de STT usando Whisper
│   ├── tts.py           # Implementación de TTS usando Coqui TTS o gTTS
│   ├── flujo.py         # Definición del flujo conversacional
│   └── utils.py         # Funciones utilitarias
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Documentación del proyecto
```

pip install -r requirements.txt

## Requisitos del sistema

Antes de instalar las dependencias de Python, asegúrate de tener instalados los siguientes paquetes del sistema (necesarios para grabar y reproducir audio):

```
sudo apt update
sudo apt install -y ffmpeg mpg123 alsa-utils
```

## Instalación

Ubícate en la carpeta `asistente-restaurante` y ejecuta:

```
pip install -r requirements.txt
```


## Uso

Puedes ejecutar el asistente en dos modos:

- **Modo voz (requiere micrófono y parlantes):**
  ```
  python src/main.py
  ```
- **Modo texto (desarrollo, sin audio):**
  ```
  python src/main.py --texto
  ```

## Flujo Conversacional

El asistente guiará al usuario a través de las siguientes preguntas:

1. ¿Retiro o envío a domicilio?
2. Si elige envío a domicilio, se le pedirá la dirección.
3. Luego, se le preguntará sobre los productos del pedido.
4. Finalmente, se le consultará sobre la forma de pago.

Al finalizar, el asistente simulará el envío del pedido.


## Ejemplos de Uso

- **Iniciar el asistente en modo voz:**
  ```
  python src/main.py
  ```
- **Iniciar el asistente en modo texto (desarrollo):**
  ```
  python src/main.py --texto
  ```
- **Realizar un pedido:** Responde a las preguntas del asistente para completar tu pedido.

## Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar el proyecto, por favor abre un issue o un pull request en el repositorio.

## Autor

Hecho por Martin Lucero (Tinchopps)

Web: [www.tinchopps.com.ar](https://www.tinchopps.com.ar)

## Ejemplo de prompt para IA (GPT/ElevenLabs)

Prompt para GPT:

```
Eres un asistente virtual para un restaurante. Tu tarea es guiar al usuario para tomar un pedido de comida. Haz preguntas claras y cortas, una por vez. El flujo debe ser:

1. Pregunta si el pedido es para retirar o envío a domicilio.
2. Si es envío, pide la dirección.
3. Pregunta qué productos desea pedir.
4. Pregunta la forma de pago (efectivo o tarjeta).
5. Al final, confirma el pedido y agradece.

Ejemplo de interacción:
Asistente: ¿Retiro o envío a domicilio?
Usuario: Envío.
Asistente: ¿Cuál es la dirección de entrega?
Usuario: Calle Falsa 123.
Asistente: ¿Qué productos deseas pedir?
Usuario: 2 pizzas y una coca.
Asistente: ¿Cómo deseas pagar, efectivo o tarjeta?
Usuario: Tarjeta.
Asistente: ¡Perfecto! Tu pedido será enviado a Calle Falsa 123. ¡Gracias por tu compra!
```

Prompt para ElevenLabs (TTS):
```
¡Perfecto! Tu pedido será enviado a Calle Falsa 123. ¡Gracias por tu compra!
```

## Integración con API de pedidos

Al finalizar el flujo, puedes enviar el pedido a una API externa así:

```python
import requests

pedido = {
    "direccion": "Calle Falsa 123",
    "productos": ["pizza", "helado"],
    "forma_pago": "tarjeta"
}

url = "https://api.restaurante.com/pedidos"
response = requests.post(url, json=pedido)

if response.status_code == 201:
    print("Pedido enviado correctamente.")
else:
    print("Error al enviar el pedido.")
```

Ajustar la URL y los campos según la documentación de la API real.

## Licencia

Este proyecto es de código abierto y se puede utilizar y modificar libremente.
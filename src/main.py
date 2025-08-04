
from flujo import FlujoConversacional



import sys

def main():
    modo_voz = True
    if len(sys.argv) > 1 and sys.argv[1] == "--texto":
        modo_voz = False
        print("Iniciando asistente en modo TEXTO (desarrollo). Todas las respuestas serán por teclado.")
    else:
        print("Iniciando asistente por voz. Asegúrate de tener un micrófono y altavoces conectados.")
        print("Las respuestas se graban durante 5 segundos después de cada pregunta.")
    asistente = FlujoConversacional(modo_voz=modo_voz)
    asistente.iniciar_flujo()

if __name__ == "__main__":
    main()
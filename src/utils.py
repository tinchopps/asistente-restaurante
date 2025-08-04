def guardar_audio(archivo_audio, contenido):
    with open(archivo_audio, 'wb') as f:
        f.write(contenido)

def cargar_audio(archivo_audio):
    with open(archivo_audio, 'rb') as f:
        return f.read()

def validar_direccion(direccion):
    # Aquí puedes implementar una lógica simple para validar la dirección
    return len(direccion) > 0

def validar_pago(metodo_pago):
    # Aquí puedes implementar una lógica simple para validar el método de pago
    metodos_validos = ['efectivo', 'tarjeta']
    return metodo_pago in metodos_validos
#Para validar que la respuesta del servidor sea la esperada, se puede utilizar un assert para comparar el código de estado de la respuesta con el código de estado esperado. Si los códigos no coinciden, se puede imprimir un mensaje de error que indique cuál era el código esperado y cuál fue el recibido.
def validacion(respuesta,status_code):
    assert respuesta.status_code == status_code,(
        f"Se esperaba el codido http:{status_code},"
        f"peeero, se recibió {respuesta.status_code}"
    )
import requests

#Guardo la url en una constante para no repetirla en cada metodo
URL= 'https://jsonplaceholder.typicode.com/posts'

#Para este metodo GET no es necesario enviar ningun dato, solo la url y el endpoint que queremos consultar.
def obtener_publicaciones():
    return requests.get(f"{URL}/1")

#Metodo para crear una publicacion, en este caso es necesario enviar un diccionario con los datos que queremos enviar al endpoint.
def crear_publicacion():
    datos ={
        "title": "Mi primera vez creando una publicacion",
        "body": "estoy aprendiendo APIS CON PYTHON Y REQUESTS",
        "userId": 1
    }
    respuesta = requests.post(URL,json=datos)
    return respuesta

#Metodo para eliminar una publicacion, en este caso es necesario especificar el ID de la publicacion que queremos eliminar.
def eliminar_publicacion():
    return requests.delete(f"{URL}/1")

#Metodo para obtener un endpoint que no existe, esto nos permitirá probar la respuesta del servidor ante una solicitud inválida.
def obtener_endpoint_inexistente():
    return requests.get(f"{URL}/endpoint_inexistente")
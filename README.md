
*Automatización de Pruebas de API con Python y Pytest*

Este repositorio contiene un framework de automatización de pruebas para servicios RESTful, desarrollado en Python utilizando Pytest como motor de ejecución y la librería Requests para el manejo de peticiones HTTP.

Requisitos Previos

Antes de comenzar, asegúrate de tener instalado lo siguiente en tu entorno local:
• Python 3.9 o superior
• pip (gestor de paquetes de Python)
• Git

Estructura del Proyecto

El proyecto sigue una arquitectura modular para facilitar el mantenimiento y la escalabilidad de los casos de prueba:
Mostrar código
Descargar SVG del diagrama

Instalación y Configuración

1. Clonar el repositorio:bash
git clone <URL_DEL_REPOSITORIO>
cd proyecto-api-automation
Usa el código con precaución.
2. Crear y activar un entorno virtual:
	• En Linux/macOS:bash
python3 -m venv venv
source venv/bin/activate
Usa el código con precaución.
	• En Windows:bash
python -m venv venv
venv\Scripts\activate
Usa el código con precaución.
3. Instalar las dependencias:bash
pip install -r requirements.txt
Usa el código con precaución.
4. Configurar variables de entorno:
Duplica el archivo .env.example, renómbralo a .env y completa los valores correspondientes (URL base, credenciales, tokens, etc.):bash
cp .env.example .env
Usa el código con precaución.

Ejecución de Pruebas

Puedes ejecutar toda la suite o filtrar pruebas específicas utilizando los comandos de Pytest:
• Ejecutar todas las pruebas:bash
pytest
Usa el código con precaución.
• Ejecutar con salida detallada (verbose):bash
pytest -v
Usa el código con precaución.
• Ejecutar un archivo de pruebas específico:bash
pytest tests/test_users.py
Usa el código con precaución.
• Ejecutar pruebas por marcador (ej. smoke o regression):bash
pytest -m smoke
Usa el código con precaución.

Reportes

Si tienes configurado pytest-html o allure-pytest en tus dependencias, puedes generar reportes visuales tras la ejecución:
• Reporte HTML estándar:bash
pytest --html=reports/report.html --self-contained-html
Usa el código con precaución.

Buenas Prácticas del Repositorio

• Aislamiento: Cada prueba debe ser independiente y no depender del estado dejado por otra.
• Reutilización: Toda la lógica de conexión y armado de peticiones HTTP debe residir en la carpeta resources/, manteniendo los archivos en tests/ enfocados únicamente en las validaciones (assert).
• Datos sensibles: Nunca subas el archivo .env ni credenciales reales al control de versiones.
La estructura propuesta asume una separación entre la lógica de peticiones (resources/) y las aserciones (tests/), usando requests (aunque mencionaste resources, en el ecosistema de Python/Pytest la librería estándar para consultas HTTP es requests, así que lo adapté a esa convención).
Si quieres que ajuste el documento a tu proyecto exacto, indícame:
• Estructura actual de tus carpetas y archivos
• Librería de reportes o herramientas extra que utilices (ej. Allure, Pydantic, Docker, CI/CD)
• Nombre y propósito específico de la API que estás probando
        
       
##Propósito del proyecto##

Este proyecto automatiza las pruebas funcionales de una aplicación web de e-commerce, con el fin de validar que sus flujos principales funcionen correctamente y detectar errores de forma rápida y repetible. Los tests, escritos en Python con pytest y Selenium WebDriver, verifican que un usuario pueda:

Iniciar sesión con credenciales válidas.
Acceder al catálogo de productos.
Seleccionar un producto y agregarlo al carrito.

Cada prueba informa su resultado (PASSED o FAILED) y, al finalizar la ejecución, se genera un reporte en HTML que permite revisar el estado de la aplicación de un vistazo.


#Tecnologías utilizadas"

Python: lenguaje de los tests.
pytest: framework para organizar y ejecutar las pruebas.
Selenium WebDriver: automatización del navegador.
pytest-html: generación del reporte HTML (si usás otro plugin, cambiá el nombre).
Visual Studio Code: entorno de desarrollo.

#Instrucciones de instalación de dependencias#

1° Debemos posicionarnos en la terminal.
2° Se instalan con el comando pip install
Pytest: pip install pytest
Selenium:pip install selenium 
Selenium webmanager:pip install selenium webdriver-manager
Reporte HTML: pip install pytest-html
Para consultas https: pip intall resources

#Comando para ejecutar las pruebas con pytest#

pytest -v --html=reporte.html

#Comando para ejecutar las pruebas HTTPS en la carpeta "automatizacionApi"#
resources -v

Aquí tienes tu README.md actualizado con toda la información específica de tu proyecto, formateado con Markdown limpio y corregido en sus comandos:
README.md

Automatización de Pruebas E-Commerce y API


Propósito del Proyecto

Este proyecto automatiza las pruebas funcionales de una aplicación web de e-commerce y sus servicios API, con el fin de validar que sus flujos principales funcionen correctamente y detectar errores de forma rápida y repetible.
Los tests funcionales de interfaz, escritos en Python con pytest y Selenium WebDriver, verifican que un usuario pueda:
• Iniciar sesión con credenciales válidas.
• Acceder al catálogo de productos.
• Seleccionar un producto y agregarlo al carrito.
Cada prueba informa su resultado (PASSED o FAILED) y, al finalizar la ejecución, se genera un reporte en HTML que permite revisar el estado de la aplicación de un vistazo.

Tecnologías Utilizadas

• Python: Lenguaje de programación principal de los tests.
• pytest: Framework para organizar y ejecutar las pruebas.
• Selenium WebDriver: Automatización e interacción con el navegador web.
• WebDriver Manager: Gestión automática de los drivers del navegador.
• pytest-html: Generación de reportes visuales en formato HTML.
• Resources: Librería utilizada para consultas y pruebas HTTP/HTTPS.
• Visual Studio Code: Entorno de desarrollo.

Instalación de Dependencias

1. Abre una terminal y ubícate en la carpeta raíz del proyecto.
2. Ejecuta los siguientes comandos para instalar las librerías necesarias:
bash
pip install pytest
pip install selenium
pip install webdriver-manager
pip install pytest-html
pip install resources
Usa el código con precaución.
(Opcional) Puedes instalar todas las dependencias en una sola línea:
bash
pip install pytest selenium webdriver-manager pytest-html resources
Usa el código con precaución.

Ejecución de Pruebas


Pruebas Funcionales Web (UI)

Para ejecutar la suite de Selenium y generar el reporte HTML:
bash
pytest -v --html=reporte.html
Usa el código con precaución.

Pruebas de API (HTTPS)

Para ejecutar las pruebas ubicadas dentro de la carpeta automatizacionApi:
bash
cd automatizacionApi
resources -v

#Archivo que contiene la clase LoginPage, que representa la página de login de la aplicación. Esta clase contiene los locatores y métodos necesarios para interactuar con los elementos de la página.
from selenium.webdriver.common.by import By

#CREO LA CLASE LOGINPAGE
class LoginPage:
    
    #CREO EL CONSTRUCTOR DE LA CLASE
    def __init__(self, driver):
        self.driver = driver

        #CREO LOS LOCATORS DE LOS ELEMENTOS DE LA PAGINA LOGIN
        self.username = (By.ID, "user-name") #ESTRUCTURA DE DATOS TUPLA (BY, VALUE)
        self.password = (By.ID, "password") #ESTRUCTURA DE DATOS TUPLA (BY, VALUE)
        self.login_button = (By.ID, "login-button") #ESTRUCTURA DE DATOS TUPLA (BY, VALUE)
        self.error_message = (By.CSS_SELECTOR, "[data-test='error']") #ESTRUCTURA DE DATOS TUPLA (BY, VALUE)

    #CREO LOS METODOS DE LA CLASE LOGINPAGE
    def ingresar_usuario(self, usuario):
        self.driver.find_element(*self.username).send_keys(usuario) #BUSCO EL ELEMENTO Y LE ENVIO EL TEXTO

    def ingresar_password(self, contraseña):
        self.driver.find_element(*self.password).send_keys(contraseña) #BUSCO EL ELEMENTO Y LE ENVIO EL TEXTO

    def hacer_login(self, usuario, contraseña):
        self.ingresar_usuario(usuario)
        self.ingresar_password(contraseña)
        self.driver.find_element(*self.login_button).click() #BUSCO EL ELEMENTO Y LE DOY CLICK  

    def obtener_mensaje_error(self):
        return self.driver.find_element(*self.error_message).text #BUSCO EL ELEMENTO Y OBTENGO EL TEXTO 
#Archivo que contiene la clase InventoryPage, que representa la página de inventario de la aplicación. Esta clase contiene los locatores y métodos necesarios para interactuar con los elementos de la página.
from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    #LOCATORES
        self.logo = (By.CLASS_NAME, 'app_logo')

    def obtener_logo( self ):
        """
            Devuelve el texto del logo
        """
        return self.driver.find_element(
            *self.logo
        ).text

    # def obtener_logos(self):
    #     return self.driver.find_element(
    #         *self.logo
    #     )
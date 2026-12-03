import logging
import pathlib

# 1) Carpeta donde se almacenarán los logs
audit_dir = pathlib.Path('logs')
audit_dir.mkdir(exist_ok=True)
# 2) Configuración global
logging.basicConfig(
 filename=audit_dir / 'suite.log', # Ruta del archivo de log
 level=logging.INFO, # INFO y superiores
 format='%(asctime)s %(levelname)s %(name)s – %(message)s',
 datefmt='%H:%M:%S',
 force=True
)
# 3) Logger específico que usarán los tests
logger = logging.getLogger('talentolab')





# ☑️En helpers, hacemos las funciones que vamos a necesitar para cada test☑️
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium .webdriver.chrome.options import Options
from selenium.webdriver.common.by import By # 👽 Llamar a un selector mediante by 👽
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login_helper(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    
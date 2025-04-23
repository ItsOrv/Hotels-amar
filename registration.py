from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time


def register_amar(driver):
    count = 0
    while True:
        wait = WebDriverWait(driver, 10)

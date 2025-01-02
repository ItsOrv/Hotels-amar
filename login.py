from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login_to_site(driver):
    email_input = input('Input email: ')
    email_input_field = WebDriverWait(driver, 10).until(

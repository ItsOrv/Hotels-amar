from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time
import algorithms

DATE_FILE = "date.txt"


def register_amar(driver):
    count = 0
    while True:
        wait = WebDriverWait(driver, 10)
        element = wait.until(EC.element_to_be_clickable((By.ID, "ctl00_ContentPlaceHolder1_lnk_register")))
        element.click()

        with open(DATE_FILE) as file:
            lines = file.readlines()
            if count < len(lines):
                line = lines[count].strip()
            else:
                break

        eghamat_random, vorod_random, khoroj_random, otagh_random = algorithms.random_numbers(
            eghamat_min=1, eghamat_max=10,
            vorod_min=1, vorod_max=5,
            khoroj_min=2, khoroj_max=7,
            otagh_min=3, otagh_max=9,
        )

        count += 1
        time.sleep(2)

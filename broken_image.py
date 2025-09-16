from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver =webdriver.Edge()
driver.get('https://www.lambdatest.com/selenium-playground/broken-image')
time.sleep(1)


broken_images = driver.find_elements(By.CSS_SELECTOR, 'img[src="abcd.jpg"]')

def type_alt(element, text, delay=0.1):
    """Types text into alt attribute gradually"""
    current_text = ""
    for char in text:
        current_text += char
        driver.execute_script("arguments[0].setAttribute('alt', arguments[1])", element, current_text)
        time.sleep(delay)

type_alt(broken_images[1], "do you want me to change the above?", 0.1)

time.sleep(2)

type_alt(broken_images[0], "okay this is it..", 0.1)

input("press enter to exit...")
driver.quit()
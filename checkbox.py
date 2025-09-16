from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver =webdriver.Edge()
driver.get('https://www.lambdatest.com/selenium-playground/checkbox-demo')

checkbox = driver.find_element(By.CSS_SELECTOR, 'input[type="checkbox"]')
checkbox.click()

container = driver.find_element(By.TAG_NAME, "div")
checkboxes_list = container.find_elements(By.XPATH, ".//input[@type='checkbox']")#eather this or by css selector

checkboxes_list[1].click()


button=driver.find_element(By.CSS_SELECTOR,"button.mt-20")
button.click()

input("press exit to enter...")
driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

driver = webdriver.Edge()
driver.get("https://www.lambdatest.com/selenium-playground/download-file-demo")

btn = driver.find_element(By.CLASS_NAME,'btn')
btn.click()


input("press enter to exit session...")
driver.quit()
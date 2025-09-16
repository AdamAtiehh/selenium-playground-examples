from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Edge()

driver.get("https://www.lambdatest.com/selenium-playground/auto-healing")

username=driver.find_element(By.NAME,'name')
password=driver.find_element(By.NAME,'password')
username.send_keys("testUser1")
password.send_keys("testPass1")
button = driver.find_element(By.CSS_SELECTOR, "button.selenium_btn")
button.click()

time.sleep(3)  # pauses execution for 3 seconds

change_dom_btn = driver.find_element(By.CSS_SELECTOR, "p.selenium_btn")
change_dom_btn.click()
username.clear()
password.clear()

username.send_keys("testUser2")
password.send_keys("testPass2")
button.click()


input("press enter to exit...")

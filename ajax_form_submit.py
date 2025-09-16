from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()

driver.get('https://www.lambdatest.com/selenium-playground/ajax-form-submit-demo')

name=driver.find_element(By.ID,'title')
name.clear()
name.send_keys('Hello')

message=driver.find_element(By.ID,'description')
message.clear()
message.send_keys("this is a test")

button=driver.find_element(By.ID,'btn-submit')
button.click()

input('Press Enter to Exit...')
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# Open browser
driver = webdriver.Edge()
driver.get('https://www.lambdatest.com/selenium-playground/context-menu')

div_click = driver.find_element(By.ID, 'hot-spot')

# Create action chain
actions = ActionChains(driver)#this will perform the right click

# (context click) prefrom the click
actions.context_click(div_click).perform()

time.sleep(2)

# Handle alert
alert = driver.switch_to.alert
print("Alert says:", alert.text)
alert.accept()  

input('press enter to exit...')
driver.quit()

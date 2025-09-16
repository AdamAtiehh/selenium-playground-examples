from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver =webdriver.Edge()
driver.get('https://www.lambdatest.com/selenium-playground/bootstrap-dual-list-box-demo')

# First search bar
search1 = driver.find_elements(By.NAME, "SearchDualList")[0]
# Second search bar
search2 = driver.find_elements(By.NAME, "SearchDualList")[1]


containers = driver.find_elements(By.CSS_SELECTOR, "div.well")

# First list
items1 = containers[0].find_elements(By.CSS_SELECTOR, "li.list-group-item")
for item in items1:
    print(item.text)
    item.click()

button1=driver.find_element(By.CSS_SELECTOR, "button.btn.btn-default.btn-sm.move-right")
button1.click()


time.sleep(2)


# Second list
items2 = containers[1].find_elements(By.CSS_SELECTOR, "li.list-group-item")
for item in items2:
    print(item.text)
    item.click()
    
button2=driver.find_element(By.CSS_SELECTOR, "button.block.mx-auto")
button2.click()

input("press enter to exit...")
driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()
time.sleep(0.5)
driver.get('https://www.lambdatest.com/selenium-playground/data-list-filter-demo')
time.sleep(1)

search = driver.find_element(By.ID,'input-search')
names = ['Jonathan', 'Catherine', 'Dwayne', 'Tia']  # Add more names as needed

for name in names:
    search.send_keys(name)
    time.sleep(0.5)
    search.clear()
    time.sleep(0.2)


input("press enter to exit session...")
driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()
driver.get("https://www.lambdatest.com/selenium-playground/bootstrap-date-picker-demo")
time.sleep(2)

birthday_date=driver.find_element(By.ID,'birthday')
birthday_date.send_keys('9/16/2025')

start_date= driver.find_element(By.XPATH, "//input[@placeholder='Start date']")
end_date= driver.find_element(By.XPATH, "//input[@placeholder='End date']")
start_date.send_keys('22')
end_date.send_keys('30')


input("press enter to exit.......")
driver.quit()
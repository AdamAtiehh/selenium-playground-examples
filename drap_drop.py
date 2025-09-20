from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Edge()
driver.get("https://www.lambdatest.com/selenium-playground/drag-and-drop-demo")
time.sleep(2)

# grab all draggable elements
drag_elems = driver.find_elements(By.CSS_SELECTOR, "span[draggable='true']")

elem1 = drag_elems[0]
elem2 = drag_elems[1]

drop_elem = driver.find_element(By.ID, "mydropzone")

# perform drag and drop
actions = ActionChains(driver)
actions.drag_and_drop(elem1, drop_elem).perform()
time.sleep(1)
actions.drag_and_drop(elem2, drop_elem).perform()

##################################################
time.sleep(1)

final_drag = driver.find_element(By.ID,"draggable")
final_drop = driver.find_element(By.ID,"droppable")

actions.drag_and_drop(final_drag,final_drop).perform()



input("Press Enter to close browser...")
driver.quit()

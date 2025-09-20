from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Edge()
driver.get("https://www.lambdatest.com/selenium-playground/drag-drop-range-sliders-demo")
time.sleep(2)

sliders = driver.find_elements(By.CSS_SELECTOR, "input.sp__range")
actions = ActionChains(driver)

for i, slider in enumerate(sliders, start=1):
    #drag the slider knob a bit 
    actions.click_and_hold(slider).move_by_offset(60, 0).release().perform()
    time.sleep(0.5)
    #read updated output
    output_value = slider.find_element(By.XPATH, "following-sibling::output").text
    print(f"Slider {i}: {output_value}")

input("Press Enter to close browser...")
driver.quit()

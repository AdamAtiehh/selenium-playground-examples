import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options as EdgeOptions

# Set up the browser in headless mode (runs in background)
edge_options = EdgeOptions()
# edge_options.add_argument("--headless")  # Remove this line if you want to see the browser
driver = webdriver.Edge(options=edge_options)

# Initial load
driver.get('https://www.lambdatest.com/selenium-playground/dynamic-data-loading-demo')
print("Page loaded successfully")

# Get initial state
btn = driver.find_element(By.ID, "save")
initial_text = driver.find_element(By.ID, "loading").text

print("Initial page content:")
print(initial_text if initial_text else "[Empty]")
print("\nMonitoring for changes... (Press Ctrl+C to stop)")

try:
    check_count = 0
    while True:
        #click the button to refresh data
        btn.click()
        
        time.sleep(2)
        
        div = driver.find_element(By.ID, "loading")
        current_text = div.text
        
        # Check if the data has changed
        if current_text != initial_text:
            print(f"\n=== CHANGE DETECTED! ===")            
            lines = current_text.split("\n")
            if len(lines) >= 1:
                print(lines[0])
                print(lines[2])
            
            #update the initial text to the new state
            initial_text = current_text
        
        #show monitoring
        check_count += 1
        if check_count % 5 == 0:
            print(f"Still monitoring... ({check_count} checks performed)")
        
        time.sleep(3)
        
except KeyboardInterrupt:
    print("\nMonitoring stopped by user")

finally:
    driver.quit()
    print("Browser closed")
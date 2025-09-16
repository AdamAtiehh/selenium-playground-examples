from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options

# setup headless mode
options = Options()
options.add_argument("--headless")         # no UI
options.add_argument("--disable-gpu")      # avoid GPU issues
options.add_argument("--window-size=1920,1080")  # make sure full page is rendered

driver = webdriver.Edge(options=options)

driver.get("https://website.com/login")

# Fill username
username_input = driver.find_element(By.ID, "username")
username_input.send_keys("admin")

# Fill password
password_input = driver.find_element(By.ID, "password")
password_input.send_keys("your_password_here")

# Click the login button
login_button = driver.find_element(By.CSS_SELECTOR, "button.login--button")
login_button.click()

# ✅ Example: Check if login was successful
if "dashboard" in driver.current_url.lower():
    print("✅ Login successful, now on dashboard")
else:
    print("❌ Login failed or still on login page")

driver.quit()

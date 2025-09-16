# 🐍 Selenium Playground Examples

A **beginner-friendly** collection of Selenium WebDriver examples with
Python.\
This repo is made for anyone who wants to **learn Selenium step by
step** using real-world demos from the [LambdaTest Selenium
Playground](https://www.lambdatest.com/selenium-playground).

------------------------------------------------------------------------

## 🚀 What's Inside

-   ✅ Setting up Selenium and WebDriver
-   ✅ Using waits (`time.sleep` vs `WebDriverWait`)
-   ✅ Finding elements by ID, Name, Class, XPath, and CSS selectors
-   ✅ Handling lists, search bars, and multiple containers
-   ✅ Clicking buttons, checkboxes, and form inputs
-   ✅ Context menu (right-click) with `ActionChains`
-   ✅ Double click, hover, and typing simulation
-   ✅ Handling alerts
-   ✅ Broken image detection & modifying attributes

------------------------------------------------------------------------

## ⚡ Setup Instructions

### 1. Install Python

Download and install Python (3.8+ recommended):\
👉 https://www.python.org/downloads/

### 2. Install Selenium

``` bash
pip install selenium
```

### 3. Install a Browser Driver

Selenium requires a **WebDriver** for your browser.

-   **Edge** → [Download Edge
    WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)
-   **Chrome** → [Download
    ChromeDriver](https://chromedriver.chromium.org/)
-   **Firefox** → [Download
    GeckoDriver](https://github.com/mozilla/geckodriver/releases)

➡️ Place the driver in your project folder or in PATH so Selenium can
find it.

### 4. First Test Script

``` python
from selenium import webdriver

driver = webdriver.Edge()  # or Chrome(), Firefox()
driver.get("https://www.google.com")
print(driver.title)
driver.quit()
```

------------------------------------------------------------------------

## 📝 Examples

### 🔎 Working with Search Bars

``` python
search1 = driver.find_elements(By.NAME, "SearchDualList")[0]
search1.send_keys("Test")
```

### 📋 Handling Lists

``` python
containers = driver.find_elements(By.CSS_SELECTOR, "div.well")
items = containers[0].find_elements(By.CSS_SELECTOR, "li.list-group-item")
for item in items:
    print(item.text)
    item.click()
```

### 🖱️ Right Click (Context Menu)

``` python
from selenium.webdriver.common.action_chains import ActionChains

div_click = driver.find_element(By.ID, 'hot-spot')
actions = ActionChains(driver)
actions.context_click(div_click).perform()

alert = driver.switch_to.alert
print(alert.text)
alert.accept()
```

### 🖼️ Handling Broken Images

``` python
broken_images = driver.find_elements(By.CSS_SELECTOR, 'img[src="abcd.jpg"]')
driver.execute_script("arguments[0].setAttribute('alt', 'Placeholder text')", broken_images[0])
```

### ⏳ Waits

``` python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

element = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "myElement"))
)
```

------------------------------------------------------------------------

## 🎯 Why This Repo?

This repo is **friendly for beginners** who want to learn Selenium
without being overwhelmed.\
Each example is tested on **LambdaTest Selenium Playground** for easy
reproducibility.

------------------------------------------------------------------------

## 📌 Resources

-   [Selenium Docs](https://www.selenium.dev/documentation/)
-   [LambdaTest
    Playground](https://www.lambdatest.com/selenium-playground/)
-   [WebDriver Manager for
    Python](https://github.com/SergeyPirogov/webdriver_manager)

------------------------------------------------------------------------

## 💡 Contribute

Feel free to fork and add more Selenium examples 🚀

------------------------------------------------------------------------

## 🧑‍💻 Author

Made with ❤️ while learning Selenium and automation.

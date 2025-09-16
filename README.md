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

## 📌 Resources

-   [Selenium Docs](https://www.selenium.dev/documentation/)
-   [LambdaTest
    Playground](https://www.lambdatest.com/selenium-playground/)
-   [WebDriver Manager for
    Python](https://github.com/SergeyPirogov/webdriver_manager)

------------------------------------------------------------------------

## 🧑‍💻 Author

Made with ❤️ while learning Selenium and automation.

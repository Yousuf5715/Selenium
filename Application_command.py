import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.maximize_window()
time.sleep(5)
print(driver.title)
print(driver.current_url)
print(driver.page_source)
time.sleep(5)
driver.quit()  # Good practice to close the browser

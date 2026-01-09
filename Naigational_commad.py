import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get(r"https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)

driver.get(r"https://practicetestautomation.com/practice-test-login/")
driver.maximize_window()
time.sleep(5)
driver.back()
time.sleep(5)
driver.forward()
time.sleep(5)
driver.refresh()
time.sleep(5)


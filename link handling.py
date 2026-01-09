import time

from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.maximize_window()

time.sleep(5)
links=driver.find_elements('tag name','a')

for i in links:
    print(len(links))




for i in links:
    print(i.text)

for i in links:
    if i.text == "PRACTICE":
        i.click()
        break
time.sleep(5)  
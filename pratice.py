import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.maximize_window()

driver.find_element('xpath',"//input[@name='username']").send_keys('Yosdfghd')
driver.find_element('xpath',"//button[text()='Submit']").click()

time.sleep(3)


time.sleep(5)
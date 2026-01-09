#multiple frame handling

import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://demoapps.qspiders.com/ui/frames/multiple?sublist=2")
driver.maximize_window()

iframes = driver.find_elements(By.TAG_NAME, "iframe")

# -------- First frame --------
driver.switch_to.frame(iframes[0])

driver.find_element(By.ID, "email").send_keys("Admin@gmail.com")
time.sleep(2)
driver.find_element(By.ID, "password").send_keys("Admin@1234")
time.sleep(2)
driver.find_element(By.ID, "confirm-password").send_keys("Admin@1234")
time.sleep(2)
driver.find_element(By.ID, "submitButton").click()
time.sleep(2)
driver.switch_to.default_content()

# -------- Second frame --------
driver.switch_to.frame(iframes[1])

driver.find_element(By.ID, "username").send_keys("Yousuf")
time.sleep(2)
driver.find_element(By.ID, "password").send_keys("Admin@1234")
time.sleep(2)
driver.find_element(By.ID, "submitButton").click()
time.sleep(2)

driver.switch_to.default_content()

time.sleep(5)
driver.quit()

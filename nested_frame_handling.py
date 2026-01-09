#Handling Nested Frame

import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://demoapps.qspiders.com/ui/frames/nested?sublist=1")
driver.maximize_window()

# Switch to outer frame
OF = driver.find_elements(By.TAG_NAME, "iframe")
driver.switch_to.frame(OF[0])
time.sleep(1)

# Switch to inner frame (now locate inside outer frame)
IF = driver.find_elements(By.TAG_NAME, "iframe")
driver.switch_to.frame(IF[0])
time.sleep(1)

# Now access the email input
driver.find_element(By.ID, "email").send_keys("Admin@gmail.com")
time.sleep(1)

# Now access the password input
driver.find_element(By.ID, "password").send_keys("Admin@1234")
time.sleep(1)

# Now access the Confirm Password input
driver.find_element(By.ID, "confirm-password").send_keys("Admin@1234")
time.sleep(1)

# Now click on the Signup button
driver.find_element(By.ID,"submitButton").click()
time.sleep(1)



# Go back to main page
driver.switch_to.default_content()

time.sleep(10)
driver.close()
driver.quit()
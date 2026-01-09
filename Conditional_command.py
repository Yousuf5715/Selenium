import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get(r"https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)

name_text_box = driver.find_element('id', 'name')  # Correct ID for login page [attached_file:1]
print(name_text_box.is_enabled())
print(name_text_box.is_displayed())
time.sleep(3)

radio_button = driver.find_element('id', 'male')  # Radio button exists on this page
print(radio_button.is_enabled())
radio_button.click()
print(radio_button.is_selected())
time.sleep(5)
driver.quit()




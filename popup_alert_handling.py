

import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.get(r"https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)

#simple alert
driver.find_element('id','alertBtn').click()
time.sleep(5)
var=driver.switch_to.alert
var.accept()  #ok
#var.dismiss()

#confirmation alert

driver.find_element('id','confirmBtn').click()
time.sleep(5)
var1=driver.switch_to.alert
var1.accept()
#var1.dismiss()

#prompt alert
driver.find_element('id','promtBtn').click()
time.sleep(5)
var2=driver.switch_to.alert
var2.send_keys('Senorita')
var2.accept()
#var2.dismiss()

time.sleep(5)

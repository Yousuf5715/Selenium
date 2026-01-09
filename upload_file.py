import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)

#single file upload

choose_button=driver.find_element('id','singleFileInput')
file=r''
choose_button.send_keys(file)

time.sleep(5)
driver.quit()




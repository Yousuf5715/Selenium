import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get(r'https://demoapps.qspiders.com/ui/frames?sublist=0')
driver.maximize_window()
time.sleep(5)

F=driver.find_element("xpath", '//iframe[@class="w-full h-96"]')
driver.switch_to.frame(F)
driver.find_element("id", 'username').send_keys("shaktiman")

#to witch the driver focus back to the default webpage we will use

driver.switch_to.default_content()

#to switch the driver focus to the parent/outer frame we will use

driver.switch_to.parent_frame()

time.sleep(5)
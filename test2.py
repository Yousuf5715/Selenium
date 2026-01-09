import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.implicitly_wait(30)
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

driver.maximize_window()
#time.sleep(10)

#synchronization
driver.find_element('name','username').send_keys('Admin')

driver.find_element('name','password').send_keys('admin123')

driver.find_element('xpath',"//button[@type='submit']").click()
#time.sleep(20)
driver.find_element('xpath',"//a[@class='oxd-main-menu-item active").click()

time.sleep(5)
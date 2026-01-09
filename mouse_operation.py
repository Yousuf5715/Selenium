import time
from selenium import webdriver
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demoapps.qspiders.com/ui/clickHold?sublist=0")
driver.maximize_window()
time.sleep(5)

ob=ActionChains(driver)

#click and hold
circle=driver.find_element('id','circle')
ob.click_and_hold(circle).perform()
time.sleep(5)
#TO release
ob.click_and_hold(circle).perform()
ob.pause(2)
ob.release().perform()

time.sleep(5)
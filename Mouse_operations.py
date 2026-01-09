import time
from platform import release

from selenium import webdriver
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)

ob=ActionChains(driver)
#right click
#ele=driver.find_element('id','name')
#ob.context_click(ele).perform()
#time.sleep(5)

#double click

#name_label=driver.find_element('xpath',"//label[text()='Name:']")
#ob.double_click(name_label).perform()
#time.sleep(5)

#click and hold
circle=driver.find_element('id','circle')
ob.click_and_hold(circle).perform()
time.sleep(5)


#TO release
ob.click_and_hold(circle).perform()
ob.pause(2)
ob.release().perform()

time.sleep(5)
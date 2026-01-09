import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
#driver.get(r"https://demoapps.qspiders.com/ui/dragDrop?sublist=0")

driver.maximize_window()
time.sleep(5)


ob=ActionChains(driver)
#drag and drop element
'''
drag_ele=driver.find_element('xpath',"//div[text()='Drag Me']")
ob.drag_and_drop_by_offset(drag_ele, 100,0).perform()
ob.pause(2).perform()
ob.drag_and_drop_by_offset(drag_ele,0,100).perform()

time.sleep(5)   '''

#drag and drop element

mob_charger=driver.find_element('xpath',"//div[text()='Mobile Charger']")
mob_accessories=driver.find_element('xpath','//div[@class="container-drag"]/div/section[2]/div[1]')
time.sleep(5)
lap_charger=driver.find_element('xpath',"//div[text()='Lap Charger']")
lap_accesories=driver.find_element('xpath','//div[@class="container-drag"]/div/section[2]/div[2]')
time.sleep(5)
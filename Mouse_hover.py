
import time
from selenium import webdriver
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://amazon.in/")
driver.maximize_window()
time.sleep(5)


ob=ActionChains(driver)
#mouse-hover
account_list=driver.find_element('xpath','//div[@id="nav-link-accountList"]')
time.sleep(5)
your_orders=driver.find_element('xpath',"//span[text()='Your Orders']")
time.sleep(5)
#in a single line
ob.move_to_element(account_list).click().perform()
ob.pause(2)
ob.move_to_element(your_orders).click().perform()
ob.pause(2)
your_orders.click()
time.sleep(5)


time.sleep(5)
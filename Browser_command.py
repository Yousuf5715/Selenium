import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get(r"https://demoapps.qspider.com/ui/browser?sublist=0")
driver.maximize_window()
time.sleep(5)

driver.find_element('xpath', "//div[@class='px-8 pt-16 rounded-xl']/div/div[1]/div/button").click()
time.sleep(5)

driver.quit()

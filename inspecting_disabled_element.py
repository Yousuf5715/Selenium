import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demoapps.qspiders.com/ui?scenario=1")
driver.maximize_window()
time.sleep(5)

driver.find_element('xpath',"//li[text()='Disabled']").click()
time.sleep(5)
dis_ele=driver.find_element('id','name')
driver.execute_script("arguments[0].removeAttribute('disabled');",dis_ele)
dis_ele.send_keys("Senorita")
time.sleep(5)

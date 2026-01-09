import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)


ob=ActionChains(driver)
text_box=driver.find_element('id','name')
text_box.send_keys("Senorita")
ob.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
time.sleep(5)

ob.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
time.sleep(5)

ob.key_down(Keys.TAB).perform()
time.sleep(5)

ob.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
time.sleep(5)

ob.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
time.sleep(5)
ob.key_down(Keys.BACKSPACE).perform()
time.sleep(5)


#for scroll

for i in range(5):
    ob.key_down(Keys.PAGE_DOWN).perform()
    time.sleep(1)

time.sleep(5)

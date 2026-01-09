import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get(r'https://demoapps.qspiders.com/ui/browser?sublist=0')
driver.maximize_window()
time.sleep(5)
'''
driver.find_element('xpath','//div[@class="px-8 pt-16 rounded-xl "]/div/div[1]/div/button').click()
IDs=driver.window_handles
driver.switch_to.window(IDs[1])

driver.find_element('xpath',"//button[text()='Add to Cart']").click()
time.sleep(5)  '''

#it will open another tab

driver.switch_to.new_window('tab')
driver.get('https://testautomationpractice.blogspot.com/')

#it will open another window
driver.switch_to.new_window('window')
driver.get('https://testautomationpractice.blogspot.com/')

time.sleep(5)


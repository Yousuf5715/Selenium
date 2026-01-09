import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.maximize_window()
time.sleep(5)

#id locator
'''
driver.find_element('id','username').send_keys('student')
time.sleep(3)
driver.find_element('id','password').send_keys('Student123')
time.sleep(3)  '''

#name locator
'''
driver.find_element('name','username').send_keys('student')
time.sleep(3)
driver.find_element('name','password').send_keys('Student123')
time.sleep(3)    '''

#class name locator
'''
driver.find_element("class name","btn").click()
time.sleep(3)  '''

#tag name locator
'''
print_element=driver.find_elements("tag name", "input")
print(len(print_element))
'''
#link locator
'''
print_element1=driver.find_elements("link text", "a")
print(len(print_element1))

print_element2=driver.find_elements("link text", "img")
print(len(print_element2))  '''

#partial link locator
'''
driver.find_elements("link text", 'Practice Test Automation.' ).click()
time.sleep(3)   '''

#css selector
'''
driver.find_element("css selector","input[type='text']").send_keys('Yousuf')
time.sleep(3)  '''

#xpath 1.relative

driver.find_element("xpath","/html/body/div/div/section/section/div[1]/div[1]/input").send_keys('Yousuf')
time.sleep(3)

#xpath 1.relative --->1. R.xpath using attribute
'''
driver.find_element("xpath","//input[@id='username']").send_keys('Yousuf')
time.sleep(3)
driver.find_element("xpath","//input[@id='password']").send_keys('Yousuf@123')
time.sleep(3)
driver.find_element("xpath","//button[@id='submit']").click()
time.sleep(3)  '''
#xpath 1.relative --->2. R.xpath using contains
'''
driver.find_element("xpath","//button[contains(text(),'u')]").click()
time.sleep(3)  '''
'''
driver.find_element("xpath", "//input[contains(@id,'e')]").send_keys('Yousuf')
time.sleep(3)  '''
'''
a1=driver.find_element("xpath","//a[contains(text(),'a')]")
print(a1.text)  '''
'''
a2=driver.find_element("xpath","//*[contains(@class,'a')]")
print(len(a2.text))    '''

#xpath 1.relative --->2. R.xpath using start-with
'''
driver.find_element("xpath","//input[starts-with(@id,'u')]").send_keys('Yousuf')
time.sleep(3)   '''
'''
s1=driver.find_element("xpath","//a[starts-with(text(),'P')]")
print(s1)   '''

#s2=driver.find_element("xpath","//a[starts-with(text(),'P')]")
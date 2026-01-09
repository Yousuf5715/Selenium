import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get(r'https://testautomationpractice.blogspot.com/')
driver.maximize_window()
time.sleep(5)

#it takes screenshot & save it in current working directory
driver.save_screenshot('demo1.png')
time.sleep(5)

#it takes ss & save it specified location
driver.save_screenshot(r'C:\Users\yousuf ali\Pictures\Screenshots\demo2.png')

#to take ss of single element
ele=driver.find_element('id','name')
ele.screenshot('demo3.png')
time.sleep(5)


button=driver.find_element('class name','submit-btn')
button.screenshot('demo4.png')
time.sleep(5)

#taking ss after getting exception

try:
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    time.sleep(5)
    driver.find_element('id','name').send_keys('SENORITA')
    driver.find_element('li','email').send_keys('youali5715@gmail.com')
    time.sleep(5)
except:
    driver.save_screenshot('ss.png')

time.sleep(5)



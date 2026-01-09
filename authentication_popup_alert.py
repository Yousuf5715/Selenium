import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get(r'https://admin:admin@basic-auth-git-main-shashis-projects-4fa03ca5.vercel.app/')
driver.maximize_window()
time.sleep(5)
import pytest

def test_one():
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.facebook.com/")
    time.sleep(5)
    driver.close()

def test_two():
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://practicetestautomation.com/practice-test-login/")
    time.sleep(5)
    driver.close()


def test_one():
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("http://google.com")
    time.sleep(5)

def test_two():
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://practicetestautomation.com/practice-test-login/")
    time.sleep(5)


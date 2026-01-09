
import pytest
@pytest.mark.parametrize('name',('virat','Kl_Rahul','Rhit'))
def test_one(name):
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    time.sleep(5)
    driver.find_element('id','name').send_keys(name)
    time.sleep(3)
    driver.close()


@pytest.mark.parametrize(('name','email'),[('Virat','vk18@gmail.com'),('Kl_Rahul','Rahul@gmail.com')])
def test_two(name,email):
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    time.sleep(5)
    driver.find_element('id','name').send_keys(name)
    time.sleep(3)
    driver.find_element('id','email').send_keys(email)
    driver.close()

print('Completed')



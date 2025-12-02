import pytest
from selenium.webdriver.common.by import By

from Test.conftest import start_browser


def test_title(start_browser):
    driver = start_browser
    title=driver.title
    assert title=="Swag Labs","Sorry its a wrong website"
    print(title)

def test_currenturl(start_browser):
    driver = start_browser
    url=driver.current_url
    print(url)

def test_validLogin(start_browser):
    driver = start_browser
    driver.find_element(By.XPATH,"//input[@id='user-name']").send_keys("standard_user")
    driver.find_element(By.XPATH,"//input[@id='password']").send_keys("secret_sauce")
    driver.find_element(By.ID,"login-button").click()
    assert "inventory.html" in driver.current_url, "URL is not valid after login"
    assert "Products" in driver.find_element(By.XPATH,"//span[text()='Products']").text=="Products","Products page is not loaded"

@pytest.mark.parametrize("username,password,expected_error",[("","","Epic sadface: Username is required"),
  ("abcd","uuuu12","Epic sadface: Username and password do not match any user in this service"),
    ("standard_user","","Epic sadface: Password is required"),
    ("","secret_sauce","Epic sadface: Username is required")])
def test_invalidLogin(start_browser,username,password,expected_error):
    driver = start_browser
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys(username)
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    message=driver.find_element(By.XPATH,"//h3[@data-test='error']").text.strip()
    assert message==expected_error,"Incorrect error message"

def test_extractContent(start_browser):
    driver= start_browser
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    content = driver.find_element(By.TAG_NAME,"body").text
    file = open("Webpage_task_11.txt","w")
    file.write(content)
    file.close()


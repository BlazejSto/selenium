from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_python_org_search():
    driver = webdriver.Chrome()
    driver.get("https://www.python.org")
    
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Python")
    search_box.submit()
    
    time.sleep(2)
    
    assert "Python" in driver.title
    
    driver.quit()

test_python_org_search()
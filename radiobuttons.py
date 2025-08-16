import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://practice.expandtesting.com/radio-buttons")

redbutton= driver.find_element(By.ID,"red")
bluebutton= driver.find_element(By.ID,"blue")

print(redbutton.is_selected())
time.sleep(1)

bluebutton.click()
time.sleep(1)

print(bluebutton.is_selected())

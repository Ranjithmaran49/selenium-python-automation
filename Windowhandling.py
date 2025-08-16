import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Windows.html")

#parentwindow
parent = driver.current_window_handle
print(parent)
driver.find_element(By.XPATH,"//a[@href='http://www.selenium.dev']").click()
#allwindow
windows = driver.window_handles
for i in windows:
    print(i)
#switch to child window
if i!=parent:
    driver.switch_to.window(i)# i will have child window url
# do actions in child window
driver.find_element(By.XPATH,"//span[contains(text(),'Downloads')]").click()


driver.switch_to.window(parent)
#close current window
driver.close()
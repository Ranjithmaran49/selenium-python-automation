import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

chr_options = Options()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Register.html")
driver.implicitly_wait(3)

#mousemovemnts , keyboard actions

webelement1 = driver.find_element(By.XPATH,"//a[@href='Interactions.html']")

action = ActionChains(driver)

action.move_to_element(webelement1).perform()

webelement2 = driver.find_element(By.XPATH,"//a[@href = 'Selectable.html']")

action.click(webelement2).perform()
time.sleep(2)

driver.get("https://demo.automationtesting.in/Register.html")
time.sleep(2)

emailbox = driver.find_element(By.XPATH,"//input[@type='email']").click()

action.key_down(Keys.SHIFT).send_keys("ranjith2gmail.com").key_up(Keys.SHIFT).perform()
time.sleep(2)


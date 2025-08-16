import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/")

driver.find_element(By.ID,"email").send_keys("ranjithmaran77@gmail.com")
driver.find_element(By.ID,"enterimg").click()
#1 wait sleep
#time.sleep(2)
#driver.find_element(By.XPATH,"//input[@placeholder='First Name']").send_keys("Ranjith")

#2 wait Implicit wait - implicitly waiting , webdriver polls the DOM webpage
#where elements are not available immediately and need some time to load
#driver.implicitly_wait(3)
#driver.find_element(By.XPATH,"//input[@placeholder='First Name']").send_keys("Ranjith")

#3 wait Explicit Wait - hey allow your code to halt program execution
# or freeze the thread until the condition you pass it resolves
#the condition is called with a certain frequency until the timeout of the wait is elapsed
wait = WebDriverWait(driver,5)
wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='First Name']"))).send_keys("Ranjith")

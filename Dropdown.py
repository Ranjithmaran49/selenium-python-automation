import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Register.html")

select_webelement = driver.find_element(By.ID,"Skills")
sel = Select(select_webelement)

#sel.select_by_index(5)
sel.select_by_visible_text("AutoCAD")
time.sleep(2)
#sel.select_by_value("Adobe Photoshop")

#navigate
driver.get("https://www.google.com/")
print(driver.current_url)
#back
driver.back()

#refresh
driver.refresh()

#forward going to google AGAIN
driver.forward()

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.leafground.com/input.xhtml")

#1 fill the name
driver.find_element(By.ID,"j_idt88:name").send_keys("Ranjith Maran")

#2 append the country to city
driver.find_element(By.ID,"j_idt88:j_idt91").send_keys(" and TN")

#3 disabled or not
element = driver.find_element(By.ID,"j_idt88:j_idt93").is_enabled()
print(element)


#4 Retrieve a value that is already typed in box
element2= driver.find_element(By.ID,"j_idt88:j_idt97").get_attribute("value")
print(element2)

#5 clear a typed text box
driver.find_element(By.ID,"j_idt88:j_idt95").clear()




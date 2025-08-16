from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.leafground.com/link.xhtml")

#1
driver.find_element(By.LINK_TEXT,"Go to Dashboard").click()
driver.back()

#2
element= driver.find_element(By.LINK_TEXT,"Find the URL without clicking me.")
print(element.get_attribute("href"))

#3
driver.find_element(By.LINK_TEXT,"Broken?").click()
titleofpage = driver.title
if "404" in titleofpage:
    print("the link is broken i.e not working")
driver.back()

#4
alllinks = driver.find_elements(By.TAG_NAME,"a")
print("the total no. of links in page",len(alllinks))









import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Frames.html")

#switch to Frames
#using index

#driver.switch_to.frame(0)


#using name or id
#driver.switch_to.frame("singleframe")#id
#driver.switch_to.frame("SingleFrame")#name

#using web element
ele_frame = driver.find_element(By.XPATH,"//div[@id='Single']/iframe")
driver.switch_to.frame(ele_frame)

text = driver.find_element(By.TAG_NAME,"input")
text.send_keys("this is maximus meridius")
# Return to default home frame

driver.switch_to.default_content()


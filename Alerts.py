import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.leafground.com/alert.xhtml")

#1 accepting alert
alertbox1 = driver.find_element(By.ID,"j_idt88:j_idt91")
alertbox1.click()
alert1 = driver.switch_to.alert
time.sleep(1)
alert1.accept()

#2 dismiss alert
alertbox2 = driver.find_element(By.ID,"j_idt88:j_idt93")
alertbox2.click()
alert2 = driver.switch_to.alert
time.sleep(1)
alert2.dismiss()

#3 prompt alert to send keys
alertbox3 = driver.find_element(By.ID,"j_idt88:j_idt104")
alertbox3.click()
alert3 = driver.switch_to.alert
alert3.send_keys("hi")
time.sleep(1)
alert3.accept()





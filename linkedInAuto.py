import time
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.linkedin.com/checkpoint/rm/sign-in-another-account?fromSignIn=true&trk=guest_homepage-basic_nav-header-signin")
wait = WebDriverWait(driver, 15)

#credentials
email = "ranjithmaran77@gmail.com"
passkey = "Ranjith007@"
posttext="This is a Automated Post using Selenium"

driver.find_element(By.ID,"username").send_keys(email)
driver.find_element(By.ID,"password").send_keys(passkey)

driver.find_element(By.XPATH,"//button[@type ='submit']").click()

time.sleep(5)

driver.get("https://www.linkedin.com/feed/")

startpost = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(., 'Start a post')]")
))
startpost.click()
time.sleep(3)

textarea = driver.find_element(By.XPATH,"//div[@class='ql-editor ql-blank']")
textarea.click()
textarea.send_keys(posttext)

postButton = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button/span[text()='Post']/..")
))
postButton.click()

print("Successfully posted ")

driver.quit()




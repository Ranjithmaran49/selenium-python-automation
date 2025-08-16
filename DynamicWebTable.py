import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.leafground.com/calendar.xhtml;jsessionid=node01ac2lcnatarjyl5uh5cigwvel3888447.node0#")


wait = WebDriverWait(driver, 10)

# Click on the "From" date input to open the calendar
from_input = wait.until(
    EC.element_to_be_clickable((By.ID, "j_idt87:from_input"))
)
from_input.click()

# Wait for the calendar panel
wait.until(EC.visibility_of_element_located((By.ID, "j_idt87:from_panel")))

# Select month August
month_dropdown = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//select[contains(@class,'ui-datepicker-month')]")
))
month_dropdown.find_element(By.XPATH, ".//option[text()='August']").click()

# Select year 2025
year_dropdown = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//select[contains(@class,'ui-datepicker-year')]")
))
year_dropdown.find_element(By.XPATH, ".//option[text()='2025']").click()

# Get all td elements and click 20
td_elements = driver.find_elements(By.XPATH, "//*[@id='j_idt87:from_panel']//td")
for td in td_elements:
    if td.text.strip() == "20":
        td.click()
        break

time.sleep(2)
driver.quit()
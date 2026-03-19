from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/dynamic_controls")

remove_button = driver.find_element(By.CSS_SELECTOR, "#checkbox-example button")
remove_button.click()

wait = WebDriverWait(driver, 15)
wait.until(EC.text_to_be_present_in_element((By.ID, "message"), "It's gone!"))

add_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#checkbox-example button")))
add_button.click()

print("Successfully clicked Add button after waiting.")

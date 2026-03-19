from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

start_button = driver.find_element(By.CSS_SELECTOR, "#start button")
start_button.click()

wait = WebDriverWait(driver, 15)
hello_world_element = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4")))

print("Extracted Text:", hello_world_element.text)

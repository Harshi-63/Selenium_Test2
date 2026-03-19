from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://demoqa.com/select-menu")

wait = WebDriverWait(driver, 10)

select_value_dropdown = wait.until(EC.element_to_be_clickable((By.ID, "withOptGroup")))
select_value_dropdown.click()

option_to_select = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[text()='Group 2, option 1']")))
option_to_select.click()

selected_value_element = driver.find_element(By.CSS_SELECTOR, "#withOptGroup .css-1uccc91-singleValue")
selected_text = selected_value_element.text

if selected_text == "Group 2, option 1":
    print("Verification Passed: Selected value is correct ->", selected_text)
else:
    print("Verification Failed: Expected 'Group 2, option 1', got", selected_text)

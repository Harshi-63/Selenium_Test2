from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

wait = WebDriverWait(driver, 10)
js_confirm_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Click for JS Confirm')]")))
js_confirm_button.click()

wait.until(EC.alert_is_present())
alert = driver.switch_to.alert
alert.accept()

result_element = driver.find_element(By.ID, "result")
result_text = result_element.text

if result_text == "You clicked: Ok":
    print("Verification Passed: Result text is correct ->", result_text)
else:
    print("Verification Failed: Expected 'You clicked: Ok', got", result_text)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/upload")

wait = WebDriverWait(driver, 10)

file_path = os.path.abspath(__file__)
file_name = os.path.basename(file_path)

file_input = wait.until(EC.presence_of_element_located((By.ID, "file-upload")))
file_input.send_keys(file_path)

upload_button = driver.find_element(By.ID, "file-submit")
upload_button.click()

uploaded_files_element = wait.until(EC.visibility_of_element_located((By.ID, "uploaded-files")))

uploaded_name = uploaded_files_element.text.strip()

if uploaded_name == file_name:
    print("Verification Passed: Uploaded file name matches.")
else:
    print(f"Verification Failed: Expected {file_name}, got {uploaded_name}")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import glob

download_dir = os.path.join(os.getcwd(), "downloads_test")
if not os.path.exists(download_dir):
    os.makedirs(download_dir)

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
prefs = {
    "download.default_directory": download_dir,
    "download.prompt_for_download": False,
    "directory_upgrade": True
}
options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/download")

wait = WebDriverWait(driver, 10)
first_download_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".example a")))
file_name = first_download_link.text
first_download_link.click()

time.sleep(5)

downloaded_files = glob.glob(os.path.join(download_dir, "*"))
download_success = any(file_name in f for f in downloaded_files)

if download_success:
    print(f"Verification Passed: File {file_name} found in {download_dir}")
else:
    print(f"Verification Failed: File {file_name} not found.")

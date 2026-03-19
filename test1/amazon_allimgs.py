from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)

driver.get("https://www.amazon.in")
time.sleep(5)

images = driver.find_elements(By.TAG_NAME, "img")

print("Total Images:", len(images))
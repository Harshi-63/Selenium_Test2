from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time


options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.get("https://www.google.com")
time.sleep(3)

search = driver.find_element(By.NAME, "q")
search.send_keys("selenium")

time.sleep(3)

suggestions = driver.find_elements(By.CSS_SELECTOR, "ul[role='listbox'] li")

for s in suggestions:
    print(s.text)
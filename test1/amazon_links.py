from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time


options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)

driver.get("https://www.amazon.in")
time.sleep(5)

links = driver.find_elements(By.TAG_NAME, "a")

for link in links:
    print(link.get_attribute("href"))
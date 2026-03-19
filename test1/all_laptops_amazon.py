

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.get("https://www.amazon.in")
time.sleep(3)

search = driver.find_element(By.ID, "twotabsearchtextbox")
search.send_keys("laptop")

driver.find_element(By.ID, "nav-search-submit-button").click()

time.sleep(5)

products = driver.find_elements(By.CSS_SELECTOR, "h2 span")

for p in products:
    print(p.text)
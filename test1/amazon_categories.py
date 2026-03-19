from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)


driver.get("https://www.amazon.in")

time.sleep(5)


categories = driver.find_elements(By.CSS_SELECTOR, "ul.nav-ul li.nav-li a.nav-a")
# categories = driver.find_elements(By.XPATH, "//ul[@class='nav-ul']//li[@class='nav-li']//a[@class='nav-a']")
# categories = driver.find_elements(By.XPATH, "//a[@class='nav-a']")

print("Amazon Categories:\n")

for cat in categories:
    print(cat.text)
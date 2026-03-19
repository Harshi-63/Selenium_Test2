from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)

driver.get("https://www.imdb.com/chart/top")

time.sleep(5)

# movies = driver.find_elements(By.XPATH, "//ul[contains(@class,'ipc-metadata-list')]//h3")
# movies = driver.find_elements(By.CSS_SELECTOR, "ul.ipc-metadata-list h3")
movies = driver.find_elements(By.CSS_SELECTOR, "h3.ipc-title__text")

for i in range(10):
    print(movies[i].text)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)

driver.get("https://www.w3schools.com/html/tryit.asp?filename=tryhtml_iframe")

time.sleep(5)

driver.switch_to.frame("iframeResult")

inner_frame = driver.find_element(By.TAG_NAME, "iframe")

driver.switch_to.frame(inner_frame)

heading = driver.find_element(By.TAG_NAME, "h1")

print(heading.text)
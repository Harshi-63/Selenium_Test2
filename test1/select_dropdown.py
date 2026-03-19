from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time


options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.get("https://demoqa.com/select-menu")
time.sleep(5)

dropdown = driver.find_element(By.ID, "oldSelectMenu")

select = Select(dropdown)
select.select_by_index(1)
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)

driver.get("https://demowebshop.tricentis.com/")

electronics_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Electronics")
electronics_link.click()

cell_phones_category = driver.find_element(By.XPATH, "//a[contains(text(), 'Cell phones')]")
cell_phones_category.click()

print("Successfully clicked on Cell phones category using XPath contains()")

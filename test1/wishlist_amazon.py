from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)

from selenium.webdriver.common.action_chains import ActionChains

driver.get("https://www.amazon.in")
time.sleep(5)

account = driver.find_element(By.ID, "nav-link-accountList")

ActionChains(driver).move_to_element(account).perform()

time.sleep(3)

wishlist = driver.find_element(By.LINK_TEXT, "Your Wish List")
wishlist.click()
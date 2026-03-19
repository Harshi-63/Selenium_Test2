from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()


driver.get("https://demoqa.com/menu/")

wait = WebDriverWait(driver, 10)
main_item_2 = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(), 'Main Item 2')]")))

actions = ActionChains(driver)
actions.move_to_element(main_item_2).perform()

sub_sub_list = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), 'SUB SUB LIST')]")))
actions.move_to_element(sub_sub_list).perform()

sub_sub_item_1 = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), 'Sub Sub Item 1')]")))
sub_sub_item_1.click()

print("Successfully hovered over menus and clicked Sub Sub Item 1")

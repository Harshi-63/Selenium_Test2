from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://demoqa.com/droppable")

wait = WebDriverWait(driver, 10)

draggable = wait.until(EC.visibility_of_element_located((By.ID, "draggable")))

droppable = wait.until(EC.visibility_of_element_located((By.ID, "droppable")))

actions = ActionChains(driver)
actions.drag_and_drop(draggable, droppable).perform()

dropped_text = droppable.text

if dropped_text == "Dropped!":
    print("Verification Passed: The text changed to Dropped!")
else:
    print("Verification Failed: Expected Dropped!, got", dropped_text)

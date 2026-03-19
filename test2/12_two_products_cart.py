from selenium import webdriver
from selenium.webdriver.common.by import By
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)


driver.get("https://demowebshop.tricentis.com/")

books_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Books")
books_link.click()

add_to_cart_buttons = driver.find_elements(By.CSS_SELECTOR, ".product-box-add-to-cart-button")

products_added = 0
for button in add_to_cart_buttons:
    if products_added >= 2:
        break
    button.click()
    products_added += 1
    time.sleep(1.5)
    
cart_link = driver.find_element(By.CLASS_NAME, "cart-label")
driver.execute_script("arguments[0].click();", cart_link)

cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item-row")

qty_inputs = driver.find_elements(By.CSS_SELECTOR, ".qty-input")
total_qty = sum([int(q.get_attribute("value")) for q in qty_inputs])

if total_qty == 2:
    print("Verification Passed: Total number of products added is 2.")
else:
    print(f"Verification Failed: Expected 2, got {total_qty}.")

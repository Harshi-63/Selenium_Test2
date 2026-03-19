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

if add_to_cart_buttons:
    add_to_cart_buttons[0].click()
    time.sleep(2) 
    
    cart_link = driver.find_element(By.CLASS_NAME, "ico-cart")
    cart_link.click()
    
    cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item-row")
    if len(cart_items) > 0:
        print("Verification Passed: At least one product is present in the cart.")
    else:
        print("Verification Failed: Cart is empty.")
else:
    print("No products found to add to cart.")

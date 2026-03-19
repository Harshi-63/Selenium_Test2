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

products = driver.find_elements(By.CLASS_NAME, "product-item")
books_added = 0

for product in products:
    price_element = product.find_element(By.CSS_SELECTOR, ".price.actual-price")
    price_text = price_element.text.strip().replace("$", "")
    if not price_text:
        continue
        
    price = float(price_text)
    
    if price < 20.00:
        add_button = product.find_element(By.CSS_SELECTOR, ".product-box-add-to-cart-button")
        add_button.click()
        books_added += 1
        time.sleep(1.5)
        
print(f"Successfully added {books_added} books priced below $20 to the cart.")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://demoqa.com/select-menu")

multi_select_element = driver.find_element(By.ID, "cars")
driver.execute_script("arguments[0].scrollIntoView();", multi_select_element)

select = Select(multi_select_element)
select.select_by_value("volvo")
select.select_by_value("saab")
select.select_by_value("opel")

selected_options = select.all_selected_options
print("Selected standard multi select options:")
for option in selected_options:
    print(option.text)

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

options = Options()
service = Service(executable_path="./msedgedriver.exe")

driver = webdriver.Edge(service=service, options=options)
driver.maximize_window()
driver.get("https://www.google.com")
time.sleep(10)

# driver.implicitly_wait(2)
# popup = driver.find_element(By.ID, 'at-cv-lightbox-close')
# popup.click()

user_message = driver.find_element(By.ID, 'user-message')
user_message.clear()
user_message.send_keys('I AM EXTRA COOOOL')

time.sleep(2)
show_message_button = driver.find_element(By.CLASS_NAME, 'btn-default')
show_message_button.click()

output_message = driver.find_element(By.ID, 'display')
assert 'I AM EXTRA COOOOL' in output_message.text

# driver.close()
driver.quit()
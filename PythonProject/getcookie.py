# Selenium script to open Edge, access BambooHR, and print cookies
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.options import Options
import time

options = Options()
options.add_argument('--start-maximized')
# options.add_argument(r'--user-data-dir=C:\Users\an.phanhoai\AppData\Local\Microsoft\Edge\User Data')
# options.add_argument('--profile-directory=Default')  # 'Default' is the main profile

driver = webdriver.Edge(service=EdgeService('msedgedriver.exe'), options=options)
try:
    driver.get('https://sai.bamboohr.com')
    time.sleep(5)  # Wait for page to load; adjust as needed
    cookies = driver.get_cookies()
    print('Cookies:')
    for cookie in cookies:
        print(cookie)
finally:
    driver.quit()
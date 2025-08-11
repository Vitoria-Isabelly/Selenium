from selenium import webdriver 

import time

drive = webdriver.Chrome()

drive.get('https://freelancer.com.br/')

time.sleep(10)

drive.maximize_window()

drive.quit()


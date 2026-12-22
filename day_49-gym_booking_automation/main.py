#!/usr/bin/env python3
'''Automate your Exercise Routine'''
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

#Create Firefox Profile and folder
ACCOUNT_EMAIL = "your@testemail.com"
ACCOUNT_PASSWORD = "password123!"
GYM_URL = "https://appbrewery.github.io/gym/"
profile_path = os.path.join(os.getcwd(), "firefox_profile")
os.makedirs(profile_path, exist_ok=True)

#Add command line argument to Firefox
options = webdriver.FirefoxOptions()
options.add_argument("-profile")
options.add_argument(profile_path)

driver = webdriver.Firefox(options=options)
driver.get(GYM_URL)


input("Press Enter to quit...")
driver.quit()

#!/usr/bin/env python3
'''Automate your Exercise Routine'''
import os
from selenium import webdriver
from selenium.webdriver.common.by import By


profile_path = os.path.join(os.getcwd(), "firefox_profile")
os.makedirs(profile_path, exist_ok=True)

options = webdriver.FirefoxOptions()
options.add_argument("-profile")
options.add_argument(profile_path)

driver = webdriver.Firefox(options=options)

input("Press Enter to quit")
driver.quit()

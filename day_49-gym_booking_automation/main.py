#!/usr/bin/env python3
'''Automate your Exercise Routine'''
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Create Firefox Profile and folder
ACCOUNT_EMAIL = "your@testemail.com"
ACCOUNT_PASSWORD = "password123!"
GYM_URL = "https://appbrewery.github.io/gym/"

profile_path = os.path.join(os.getcwd(), "firefox_profile")
os.makedirs(profile_path, exist_ok=True)

# Add command line argument to Firefox
options = webdriver.FirefoxOptions()
options.add_argument("-profile")
options.add_argument(profile_path)

driver = webdriver.Firefox(options=options)
driver.get(GYM_URL)

wait = WebDriverWait(driver, 10)

# Wait for the button before clicking
wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

# Wait for the form loading before filling
email = wait.until(EC.presence_of_element_located((By.NAME, "email")))
email.send_keys(ACCOUNT_EMAIL)

pwd = driver.find_element(By.NAME, value="password")
pwd.send_keys(ACCOUNT_PASSWORD)
pwd.send_keys(Keys.ENTER)

# Wait until logged in
wait.until(EC.visibility_of_element_located((By.ID, "schedule-link")))

times = driver.find_elements(By.CSS_SELECTOR, "[id^='day-title']")
tue_slots_title = [time for time in times if "Tue" in time.text]
tue_slot_div = tue_slots_title[0].find_element(By.XPATH, "..")


tuet_slots = tue_slot_div.find_elements(
              By.CSS_SELECTOR, "[id^='class-time']")
for t in tuet_slots:
    if "6:00 PM" in t.text:
        sixpm_slot = t.find_element(
              By.XPATH, "./ancestor::div[contains(@class, 'ClassCard_cardHeader')][1]")
        sixpm_action = sixpm_slot.find_element(By.XPATH, "./div[2]").click()
        print("✅ Booked: Spin Class on Tue, Aug 12")
input("Press Enter to quit...")
driver.quit()

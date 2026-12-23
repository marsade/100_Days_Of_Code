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


def booking_status(button, name, date):
    clss_booked = 0
    wait_joined = 0
    alr_booked = 0
    date_raw = date.text.split("(")[-1]

    if ")" in date_raw:
        new_date = date_raw[:-1]
    else:
        new_date = date_raw
    if button.text == "Booked":
        alr_booked += 1
        print(f"✅ Already booked: {name} on {new_date}")
    elif button.text == "Waitlisted":
        print(f"✅ Already on waitlist: {name} on {new_date}")
    elif button.text == "Join Waitlist":
        wait_joined += 1
        button.click()
        print(f"✅ Joined waitlist for: {name} on {new_date}")
    else:
        button.click()
        clss_booked += 1
        print(f"✅ Booked: {name} on {new_date}")
    total_booked = clss_booked + alr_booked

    summary = f"   --- BOOKING SUMMARY ---\n \
    Classes booked: {clss_booked}\n \
    Waitlists joined: {wait_joined}\n \
    Already booked/waitlisted: {alr_booked}\n \
    Total Tuesday 6pm classes processed: {total_booked}\n \
    "
    return summary


def book_day(day, time):
    day_titles = driver.find_elements(By.CSS_SELECTOR, "[id^='day-title']")
    tue_title = [title for title in day_titles if day in title.text]
    tue_div = tue_title[0].find_element(By.XPATH, "..")

    tue_times = tue_div.find_elements(
              By.CSS_SELECTOR, "[id^='class-time']")
    for t in tue_times:
        if time in t.text:
            return t, tue_title[0]


booking, title = book_day("Tue", "6:00 PM")
slot_info = booking.find_element(
        By.XPATH,
        "./ancestor::div[contains(@class, 'ClassCard_cardHeader')][1]")
slot_name = slot_info.find_element(By.CSS_SELECTOR, "[id^='class-name']").text
slot_action = slot_info.find_element(By.XPATH, "./div[2]")
print(booking_status(slot_action, slot_name, title))


input("Press Enter to quit...")
driver.quit()

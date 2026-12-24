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

counts = {
    "booked": 0,
    "already_booked": 0,
    "waitlisted": 0,
}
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


def booking_status(date):
    # date_raw = date.split("(")[-1]

    # if ")" in date_raw:
    #     new_date = date_raw[:-1]
    # else:
    #     new_date = date_raw
    # if button.text == "Booked":
    #     alr_booked += 1
    #     print(f"✅ Already booked: {name} on {new_date}\n")
    # elif button.text == "Waitlisted":
    #     print(f"✅ Already on waitlist: {name} on {new_date}\n")
    # elif button.text == "Join Waitlist":
    #     wait_joined += 1
    #     button.click()
    #     print(f"✅ Joined waitlist for: {name} on {new_date}\n")
    # else:
    #     button.click()
    #     clss_booked += 1
    #     print(f"✅ Booked: {name} on {new_date}\n")
    # total_booked = clss_booked + alr_booked
    total = counts["already_booked"] + counts["booked"]
    summary = f"   --- BOOKING SUMMARY ---\n \
    Classes booked: {counts['booked']}\n \
    Waitlists joined: {counts["waitlisted"]}\n \
    Already booked/waitlisted: {counts['already_booked']}\n \
    Total {date} classes processed: {total}\n \
    "
    return summary


def book_day(day, time):
    # Find the matching title of the day requested
    day_titles = driver.find_elements(By.CSS_SELECTOR, "[id^='day-title']")
    if not day_titles:
        return None
    day_title = [title for title in day_titles if day in title.text]
    day_div = day_title[0].find_element(By.XPATH, "..")

    # Find all available times and check if matching
    tue_times = day_div.find_elements(
              By.CSS_SELECTOR, "[id^='class-time']")
    found_times = [t for t in tue_times if time in t.text]

    # Date format
    date_raw = day_title[0].text.split("(")[-1]
    if ")" in date_raw:
        new_date = date_raw[:-1]
    else:
        new_date = date_raw

    # Find available slot info and click action button
    for time in found_times:
        slot_info = time.find_element(
                By.XPATH,
                "./ancestor::div[contains(@class, 'ClassCard_cardHeader')][1]")
        slot_name = slot_info.find_element(By.CSS_SELECTOR, "[id^='class-name']").text
        slot_action = slot_info.find_element(By.XPATH, "./div[2]")
        if slot_action.text == "Booked":
            counts["already_booked"] += 1
            print(f"✅ Already booked: {slot_name} on {new_date}\n")
        elif slot_action.text == "Waitlisted":
            print(f"✅ Already on waitlist: {slot_name} on {new_date[0]}\n")
        elif slot_action.text == "Join Waitlist":
            counts["waitlisted"] += 1
            slot_action.click()
            print(f"✅ Joined waitlist for: {slot_name} on {new_date}\n")
        else:
            slot_action.click()
            counts["booked"]+= 1
            print(f"✅ Booked: {slot_name} on {new_date}\n")

    print(booking_status(new_date))
    return slot_info

## To-do : move the date format calc to book_day
def verify_bookings():
    pass



tue_booking = book_day("Tue", "6:00 PM")
thur_booking = book_day("Sat", "6:00 PM")

input("Press Enter to quit...")
driver.quit()

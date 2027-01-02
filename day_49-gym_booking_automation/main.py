#!/usr/bin/env python3
'''Automate your Exercise Routine'''
import os
import time
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

ACCOUNT_EMAIL = "your@testemail.com"
ACCOUNT_PASSWORD = "password123!"
GYM_URL = "https://appbrewery.github.io/gym/"

counts = {
    "booked": 0,
    "already_booked": 0,
    "waitlisted": 0,
}

# Create Firefox Profile and folder
profile_path = os.path.join(os.getcwd(), "firefox_profile")
os.makedirs(profile_path, exist_ok=True)

# Add command line argument to Firefox
options = webdriver.FirefoxOptions()
options.add_argument("-profile")
options.add_argument(profile_path)

driver = webdriver.Firefox(options=options)
driver.get(GYM_URL)


def retry(func, retries=7, description=None):
    for tries in range(1, retries + 1):
        print(f"Trying {description}: Attempt {tries}")
        try:
            return func()
        except TimeoutException:
            if tries == retries:
                raise TimeoutException("Page too slow")
            time.sleep(1)


def login():
    '''Login to the site'''
    wait = WebDriverWait(driver, 10)

    # Wait for the button before clicking
    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

    # Wait for the form loading before filling
    email = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    email.clear()
    email.send_keys(ACCOUNT_EMAIL)

    pwd = driver.find_element(By.NAME, value="password")
    pwd.clear()
    pwd.send_keys(ACCOUNT_PASSWORD)
    pwd.send_keys(Keys.ENTER)

    # Wait until logged in
    wait.until(EC.visibility_of_element_located((By.ID, "schedule-link")))


def booking_status():
    '''Print out booking information for classes booked'''
    total = counts["already_booked"] + counts["booked"] + counts["waitlisted"]
    summary = f"   --- BOOKING SUMMARY ---\n \
    Classes booked: {counts['booked']}\n \
    Waitlists joined: {counts["waitlisted"]}\n \
    Already booked/waitlisted: {counts['already_booked']}\n \
    Total classes processed: {total}\n \
    "
    return summary


def verify_bookings():
    '''Print all available bookings and verify if correct'''
    driver.find_element(By.ID, value="my-bookings-link").click()
    my_bookings_details = driver.find_elements(
                                 By.CSS_SELECTOR,
                                 "[class^='MyBookings_bookingDetails']")
    bookings_names = []
    for name in my_bookings_details:
        bookings_names.append(name.find_element(By.TAG_NAME, value="h3").text)
    lines = "\n".join(f"    {n}" for n in bookings_names)
    total = counts["already_booked"] + counts["booked"] + counts["waitlisted"]
    output = f"""
    --- VERIFYING ON MY BOOKINGS PAGE ---
{lines}

    --- VERIFICATION RESULT ---
    Expected: {total} {"booking" if total == 1 else "bookings"}
    Found: {len(bookings_names)} {"booking" if len(bookings_names) == 1 else "bookings"}
    {"✅ SUCCESS: All bookings verified!"
     if total == len(bookings_names)
     else f"❌ MISMATCH: {total - len(bookings_names)} bookings"}
    """
    return output


def book_day(day, time):
    '''Book chosen day and time'''
    # Find the matching title of the day requested
    day_titles = driver.find_elements(By.CSS_SELECTOR, "[id^='day-title']")
    day_title = [title for title in day_titles if day in title.text]
    if not day_title:
        print("No dates available")
        return None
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
        slot_name = slot_info.find_element(By.CSS_SELECTOR,
                                           "[id^='class-name']").text
        slot_action = slot_info.find_element(By.XPATH, "./div[2]")
        if slot_action.text == "Booked":
            counts["already_booked"] += 1
            print(f"✅ Already booked: {slot_name} on {new_date}")
        elif slot_action.text == "Waitlisted":
            counts["already_booked"] += 1
            print(f"✅ Already on waitlist: {slot_name} on {new_date}")
        elif slot_action.text == "Join Waitlist":
            counts["waitlisted"] += 1
            slot_action.click()
            print(f"✅ Joined waitlist for: {slot_name} on {new_date}")
        else:
            slot_action.click()
            counts["booked"] += 1
            print(f"✅ Booked: {slot_name} on {new_date}")


retry(func=login, description="Login")
retry(lambda: book_day("Tue", "6:00 PM"), description="booking")
retry(lambda: book_day("Thu", "6:00 PM"), description="login")
print(booking_status())
print(verify_bookings())

input("Press Enter to quit...")
driver.quit()

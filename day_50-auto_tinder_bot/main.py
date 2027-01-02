#!/usr/bin/env python3
'''Auto Tinder Swiping Bot'''
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException


EMAIL = "testemail@gmail.com"
PASSWORD = "Moja1234"
SITE_URL = "https://app.100daysofpython.dev/services/tindog/u/UwbCyuuGhbt3UBUHjUS4SuuBxnKIKqHU"


# Create Firefox profile and folder
profile_path = os.path.join(os.getcwd(), "firefox_profile")
os.makedirs(profile_path, exist_ok=True)

options = webdriver.FirefoxOptions()
options.add_argument("-profile")
options.add_argument(profile_path)

driver = webdriver.Firefox(options=options)
wait = WebDriverWait(driver, 10)
main_window = driver.current_window_handle

driver.get(SITE_URL)

login_buttons = driver.find_elements(By.XPATH, "/html/body/header/button")

# Login if not saved in profile
if login_buttons:
    # login_button = login_buttons[0]
    # login_button.click()
    wait.until(EC.element_to_be_clickable((
               By.CLASS_NAME, "tindog-cta-create"))).click()

    wait.until(EC.visibility_of_element_located((
               By.CLASS_NAME, "btn-facebark"))).click()

    wait.until(EC.number_of_windows_to_be(2))
    popup = next(w for w in driver.window_handles if w != main_window)
    driver.switch_to.window(popup)

    email = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    email.clear()
    email.send_keys(EMAIL)

    pwd = driver.find_element(By.NAME, "pass")
    pwd.clear()
    pwd.send_keys(PASSWORD)
    pwd.send_keys(Keys.ENTER)

    driver.switch_to.window(main_window)
    for _ in range(3):
        wait.until(EC.element_to_be_clickable((
                   By.CLASS_NAME, "btn-primary"))).click()

# Click the like button and handle exceptions
like_count = 0
while like_count <= 20:
    try:
        like = wait.until(EC.element_to_be_clickable((
                          By.CLASS_NAME, "btn-like")))
        like.click()
    except ElementClickInterceptedException:
        driver.find_element(By.CLASS_NAME, "match-popup-link").click()
    like_count += 1

input("Press Enter to quit...")
driver.quit()

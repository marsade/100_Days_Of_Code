#!/usr/bin/env python3
'''Cookie Clicker with Selenium'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import StaleElementReferenceException
import time

driver = webdriver.Firefox()
driver.get("https://ozh.github.io/cookieclicker/")

wait = WebDriverWait(driver, timeout=15)
english = wait.until(EC.element_to_be_clickable((By.ID, "langSelect-EN")))
english.click()

wait.until(EC.invisibility_of_element_located((By.ID, "loader")))
cookie = wait.until(EC.element_to_be_clickable((By.ID, "bigCookie")))


def check_shop():
    all_upgrades = driver.find_elements(By.CSS_SELECTOR,
                                        value=".product.unlocked.enabled")
    if len(all_upgrades) > 0:
        prod = all_upgrades[-1]
        prod.click()


def print_cookies():
    for _ in range(3):
        try:
            per_sec_text = driver.find_element(By.ID, value="cookiesPerSecond").text
            cookie_per_sec = per_sec_text.split()[-1]
            return cookie_per_sec
        except StaleElementReferenceException:
            continue


timeout = time.time() + 60*5
start = time.time()
while time.time() <= timeout:
    try:
        cookie = wait.until(EC.element_to_be_clickable((By.ID, "bigCookie")))
        cookie.click()
        if time.time() - start >= 7:
            print("Buying something...")
            check_shop()
            start = time.time()
    except ElementClickInterceptedException:
        for shimmer in driver.find_elements(By.CSS_SELECTOR, ".shimmer"):
            try:
                shimmer.click()
            except (
                    ElementClickInterceptedException, StaleElementReferenceException
                    ):
                pass
    except:
        pass

print("Been 5 minutes...")
print(f"cookies/second : {print_cookies()}")

driver.quit()

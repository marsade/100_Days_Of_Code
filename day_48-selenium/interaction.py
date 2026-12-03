#!/usr/bin/env python3
'''Print total number of Wikipedia articles'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Firefox()

# driver.get("https://en.wikipedia.org/wiki/Main_Page")

# article_count = driver.find_element(By.ID, value="mwDw")

# # Interact with an element by clicking
# # article_count.click()

# # Find element by Link Text
# all_portals = driver.find_element(By.LINK_TEXT, value="Content portals")
# all_portals.click()

# # Find the "Search" <input> by name
# search = driver.find_element(By.NAME, value="search")

# #Sending keyboard input to Selenium
# search.send_keys("Python")
# search.send_keys(Keys.ENTER)


# Challenge
driver.get("https://appbrewery.github.io/fake-newsletter-signup/")

fname = driver.find_element(By.NAME, value="fName")
lname = driver.find_element(By.NAME, value="lName")
email = driver.find_element(By.NAME, value="email")

fname.send_keys("Mars")
lname.send_keys("Ard")
email.send_keys("marsard@gmail.com")
email.send_keys(Keys.ENTER)

input("Press Enter to close...")
driver.quit()
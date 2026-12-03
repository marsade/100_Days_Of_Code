#!/usr/bin/env python3
'''Selenium Webdriver Browser'''
from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Firefox()
# Scrape Amazon
driver.get("https://www.amazon.com.tr/dp/B0BK25SY9G?ref=cm_sw_r_cp_ud_dp_V7CYD3YZW07R5KGQWS3K&social_share=cm_sw_r_cp_ud_dp_V7CYD3YZW07R5KGQWS3K")

price_dollar = driver.find_element(By.CLASS_NAME, value="a-price-whole")
price_cents = driver.find_element(By.CLASS_NAME, value="a-price-fraction")
print(f"The price is {price_dollar.text}.{price_cents.text}")

# Scrape Python Websites
driver.get("https://python.org")

search_bar = driver.find_element(By.NAME, value="q")
print(search_bar.get_attribute("placeholder"))
button = driver.find_element(By.ID, value="submit")
print(button.size)
documentation_link = driver.find_element(By.CSS_SELECTOR,
                                         value=".documentation-widget a")
bug_link = driver.find_element(By.XPATH,
                               value="/html/body/div/footer/div[2]/div/ul/li[3]/a")
print(bug_link.text)

# Challenge: Add event dates and time to dictionary
event_times_ele = driver.find_elements(By.CSS_SELECTOR,
                                       value=".event-widget time")
event_names = driver.find_elements(By.CSS_SELECTOR, value=".event-widget li a")

event_times = [ele.text for ele in event_times_ele]
event_dict = {}
for i, (time, name) in enumerate(zip(event_times, event_names)):
    event_dict[i] = {
        "time": time,
        "name": name.text
    }

print(event_dict)
input("Press Enter to close...")
driver.quit()

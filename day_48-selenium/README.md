# Day 48 - Selenium

## Intro to Selenium

Selenium lets a Python script control a real browser: open pages, find elements, read them, and interact with them like a person would. These are the basics from the early lessons.

### How Selenium works

- `webdriver.Firefox()` creates a driver, which opens the browser and acts as the bridge between my code and the browser.
- `driver.get(url)` opens a page.
- `driver.find_element(...)` returns an element object, and `driver.find_elements(...)` returns a list of every match.
- `driver.quit()` closes the whole browser and ends the session.

### Ways to find elements

| Method | Example |
| --- | --- |
| `By.ID` | `driver.find_element(By.ID, value="submit")` |
| `By.NAME` | `driver.find_element(By.NAME, value="q")` |
| `By.CLASS_NAME` | `driver.find_element(By.CLASS_NAME, value="a-price-whole")` |
| `By.LINK_TEXT` | `driver.find_element(By.LINK_TEXT, value="Content portals")` |
| `By.CSS_SELECTOR` | `driver.find_element(By.CSS_SELECTOR, value=".documentation-widget a")` |
| `By.XPATH` | `driver.find_element(By.XPATH, value="/html/body/div/footer/div[2]/div/ul/li[3]/a")` |

### Interacting with elements

- **Reading:** `.text` gets an element's text, `.get_attribute("placeholder")` gets an attribute, and `.size` gets its dimensions.
- **Clicking:** `.click()` clicks buttons and links.
- **Typing:** `.send_keys("text")` types into an input, and `send_keys(Keys.ENTER)` presses a key.
- **Practice:** scraped the price of a product on Amazon, collected the upcoming events on python.org into a dictionary of times and names, and filled in and submitted a newsletter signup form.

## What I Built

A Selenium bot that plays [Cookie Clicker](https://ozh.github.io/cookieclicker/) for 5 minutes.

## Tech stack

- **Language:** Python 3
- **Browser automation:** Selenium WebDriver
- **Browser and driver:** Firefox with geckodriver
- **Standard library:** `time` for the 5-minute timer and the 5-second shop checks

## How it works

1. Opens Cookie Clicker in Firefox and selects the language first (waits for the popup, then clicks English).
2. Waits for the loading screen to disappear so the big cookie can be clicked.
3. Clicks the cookie repeatedly in a loop. If a golden cookie lands on top of it and blocks the click, the bot clicks the golden cookie instead.
4. Every 5 seconds, checks the shop and buys the most expensive product it can afford.
5. After 5 minutes, prints the cookies per second and quits the browser.

## What I learned

- **The `time` module:** how to make a program wait for time to pass. Setting a deadline with `time.time() + 60*5` and comparing it against the current time ends a loop without blocking it, while `time.sleep()` pauses everything.
- **Selenium expected conditions:** `invisibility_of_element_located` (wait for a loading overlay to disappear) and `element_to_be_clickable` (wait until an element can be clicked).
- **Selenium's `.text`:** it returns the text inside an element even when some or all of it is wrapped in other tags nested inside.
- **Keeping the browser open (Chrome vs Firefox):** Chrome stays open after the script ends if you set `options.add_experimental_option("detach", True)`, which tells chromedriver not to close Chrome when it shuts down. Firefox's geckodriver has no equivalent, so the browser closes when the script ends. To keep it open, pause the script with `input()` before `driver.quit()`.
# Day 50 - Auto Tinder Bot

A Selenium bot that logs in to Tindog, a Tinder-style practice site, and swipes right for you.

## Features

- Logs in through the "Facebark" popup window and fills in the credentials
- Clicks through the three prompts shown after login
- Likes profiles automatically
- Handles match popups that block the like button
- Skips the login when a session is already saved

## How to run

You need Python 3, Firefox and Selenium.

1. Install Selenium: `pip install selenium`
2. Set `SITE_URL`, `EMAIL` and `PASSWORD` at the top of `main.py` (test credentials only)
3. Run `python3 main.py`
4. Press Enter to quit when the swiping is done

Keep the generated `firefox_profile/` folder out of Git, as it holds session cookies.

## Code highlights

Finding the popup window without relying on its position in the list:

```python
wait.until(EC.number_of_windows_to_be(2))
popup = next(w for w in driver.window_handles if w != main_window)
driver.switch_to.window(popup)
```

Recovering when a match popup covers the like button:

```python
try:
    like = wait.until(EC.element_to_be_clickable((
                      By.CLASS_NAME, "btn-like")))
    like.click()
except ElementClickInterceptedException:
    driver.find_element(By.CLASS_NAME, "match-popup-link").click()
```

## What I learned

- Switching between browser windows with `window_handles` and `switch_to.window()`
- A button can pass `element_to_be_clickable` and still be covered, which raises `ElementClickInterceptedException`
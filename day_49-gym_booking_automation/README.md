# Day 49 - Selenium Gym Booking Automation

A Selenium bot that logs in to the [App Brewery practice gym site](https://appbrewery.github.io/gym/), books classes and checks the result.

## What I built

- Logs in using a dedicated Firefox profile, so data and settings persist between runs
- Books the 6:00 PM classes on Tuesday and Thursday, or joins the waitlist
- Retries steps that time out (up to 7 attempts)
- Prints a booking summary and verifies it against the **My Bookings** page

## How to run

1. Install Firefox and Selenium: `pip install selenium`
2. Set `ACCOUNT_EMAIL` and `ACCOUNT_PASSWORD` in `main.py` to your test account
3. Run `python main.py`

On the first run, register that account in the Selenium window, as it only exists in that browser profile.

> Add `firefox_profile/` to `.gitignore`. It holds cookies and possibly saved logins.

## What I learned

- Chrome takes `--user-data-dir=<path>` as one argument. Firefox takes `-profile` and the path as two.
- `-profile` uses the folder directly, while `FirefoxProfile` works on a temporary copy.

### Expected conditions

| Condition | What it waits for |
|---|---|
| `presence_of_element_located` | Element is in the DOM, possibly hidden |
| `visibility_of_element_located` | Element is in the DOM and displayed, with a non-zero size |
| `element_to_be_clickable` | Element is visible and enabled (does not check for overlays) |
| `invisibility_of_element_located` | Element is hidden or gone, e.g. a loading spinner |

### Finding elements

- CSS attribute selectors match patterns: `^=` starts with, `$=` ends with, `*=` contains. They are not regex.
- XPath `..` moves to the parent, and `ancestor::` searches upward for a matching element.
- `(.//div)[2]` is the second descendant `div`; `./div[2]` is the second direct child.

## Code highlight: retrying on a slow network
 
```python
def retry(func, retries=7, description=None):
    for tries in range(1, retries + 1):
        print(f"Trying {description}: Attempt {tries}")
        try:
            return func()
        except TimeoutException:
            if tries == retries:
                raise TimeoutException("Page too slow")
            time.sleep(1)
```
 
`retry` takes a function as an argument, so the same wrapper works for any step. A `lambda` delays a call that needs arguments:
 
```python
retry(login, description="Login")
retry(lambda: book_day("Tue", "6:00 PM"), description="booking")
```
 
It only retries steps that raise `TimeoutException`.

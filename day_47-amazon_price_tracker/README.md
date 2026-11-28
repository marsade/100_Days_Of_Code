# Amazon Price Tracker
 
A small Python script that checks the price of an Amazon product and emails me when it drops to my target price or below.

## Tech used
 
Python 3, `requests`, `BeautifulSoup4`, `python-dotenv`, `smtplib` / `email.message`, written on Linux with Vim.

## How it works
 
1. Fetches the product page with `requests`, using browser-like headers.
2. Parses the HTML with `BeautifulSoup` and reads the price from the first `.aok-offscreen` element.
3. Cleans the Turkish-formatted price (`17.355,00 TL`) and converts it to a `float`.
4. If the price is at or below `target_price`, builds a message with the product name, price and link, and sends it through Gmail's SMTP server.

## Setup
 
**1. Install dependencies**
 
```bash
pip install requests beautifulsoup4 python-dotenv
```
 
**2. Create a `.env` file** in the project folder:
 
```
AMAZON_ENDPOINT=https://www.amazon.com.tr/your-product-link
MY_EMAIL=you@gmail.com
MY_PASS=your_gmail_app_password
TO_EMAIL=where_to_send_alerts@example.com
```
 
> Gmail needs an **App Password** (Google Account > Security > 2-Step Verification > App passwords), not your normal password. Keep `.env` out of Git by adding it to `.gitignore`.
 
**3. Set your target price** in `main.py`:
 
```python
target_price = 18000
```
 
**4. Run it**
 
```bash
python3 main.py
```

## What I learned
 
### 1. `UnicodeEncodeError` when sending email
`smtplib.sendmail()` was given a plain string containing a non-ASCII character (`é`) and tried to encode it as ASCII. The fix is to build the message with `EmailMessage`, set the content with `charset="utf-8"`, and send it with `send_message()`, which handles the encoding for you. That is what `send_email()` does here.
 
### 2. The mysterious `\xa0`
After splitting the price text on `"TL"`, there was a leftover `\xa0` at the end. It is a **non-breaking space** (U+00A0), which websites use to keep a number and its currency symbol together. In Python 3, `str.strip()` removes it along with normal whitespace.
 
### 3. Turkish number format
Turkish prices use `.` for thousands and `,` for decimals, so `17.355,00` has to become `17355.00` before `float()` works:
 
```python
float(price.replace(".", "").replace(",", "."))
```

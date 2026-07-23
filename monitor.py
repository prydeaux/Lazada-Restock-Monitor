import os
import requests
from playwright.sync_api import sync_playwright

# Replace this with your Lazada product URL
URL = "https://www.lazada.sg/products/i13773062548-s124743649852.html?spm=a2o42.my_wishlist.out_of_stock.79.45467a93Jke05v"

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send(msg):
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": msg
        },
        timeout=20,
    )

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto(URL, wait_until="networkidle", timeout=60000)

    html = page.content().lower()

    browser.close()

available = (
    "add to cart" in html
    and "out of stock" not in html
)

if available:
    send(f"🎉 Pokémon item appears to be back in stock!\n{URL}")
else:
    print("Still sold out.")
send("✅ GitHub Actions test successful!")

import json
import time
from playwright.sync_api import sync_playwright

BASE_URL = "https://ratiocoffee.com"
URL = "https://ratiocoffee.com/collections/machines"


def scroll_full(page):
    """Scroll until all AJAX products load."""
    last_height = page.evaluate("() => document.body.scrollHeight")

    while True:
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(2)
        new_height = page.evaluate("() => document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height


def scrape_ratio():
    products = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("→ Opening page…")
        page.goto(URL, wait_until="domcontentloaded")
        time.sleep(2)

        print("→ Scrolling to load all products…")
        scroll_full(page)

        # Wait for AJAX container
        page.wait_for_selector("#CollectionAjaxContent", timeout=20000)

        cards = page.locator("#CollectionAjaxContent .grid-product__content")
        count = cards.count()

        print(f"→ FOUND {count} PRODUCTS")

        for i in range(count):
            card = cards.nth(i)

            title = card.locator("h3").inner_text().strip()
            price = card.locator(".grid-product__price span").inner_text().strip()
            link = card.locator("a.grid-product__link").get_attribute("href")

            products.append({
                "name": title,
                "price": price,
                "url": BASE_URL + link
            })

        browser.close()

    return products


if __name__ == "__main__":
    data = scrape_ratio()
    json.dump(data, open("ratio_products.json", "w"), indent=2)
    print("DONE!")
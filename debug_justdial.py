"""
Debug script to find correct Justdial selectors
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options as ChromeOptions

# Setup Chrome
options = ChromeOptions()
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(options=options)

driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
    'source': 'Object.defineProperty(navigator, "webdriver", {get: () => undefined})'
})

try:
    print("Visiting Justdial homepage...")
    driver.get("https://www.justdial.com")
    time.sleep(5)

    print("\nSearching for Builders in Mumbai...")

    # Use direct URL
    url = "https://www.justdial.com/Mumbai/Builders"
    print(f"Navigating to: {url}")
    driver.get(url)
    time.sleep(8)

    if True:

        print(f"\nCurrent URL: {driver.current_url}")
        print(f"Page title: {driver.title}")

        # Try to find listings with various selectors
        print("\n=== TESTING SELECTORS ===\n")

        selectors_to_try = [
            ("CSS li[class*='cntanr']", By.CSS_SELECTOR, "li[class*='cntanr']"),
            ("CSS .store-details", By.CSS_SELECTOR, ".store-details"),
            ("CLASS store-details", By.CLASS_NAME, "store-details"),
            ("CSS div[class*='resultbox']", By.CSS_SELECTOR, "div[class*='resultbox']"),
            ("CSS div[class*='store']", By.CSS_SELECTOR, "div[class*='store']"),
            ("CSS article", By.CSS_SELECTOR, "article"),
            ("TAG article", By.TAG_NAME, "article"),
            ("CSS ul li", By.CSS_SELECTOR, "ul > li"),
            ("CSS div[class*='listing']", By.CSS_SELECTOR, "div[class*='listing']"),
            ("CSS div[class*='card']", By.CSS_SELECTOR, "div[class*='card']"),
        ]

        for name, by_type, selector in selectors_to_try:
            try:
                elements = driver.find_elements(by_type, selector)
                print(f"{name:30} -> Found {len(elements)} elements")

                if elements and len(elements) > 0:
                    # Print first element details
                    elem = elements[0]
                    classes = elem.get_attribute('class')
                    text_preview = elem.text[:100] if elem.text else "(no text)"
                    print(f"   First element classes: {classes}")
                    print(f"   Text preview: {text_preview}")
                    print()

            except Exception as e:
                print(f"{name:30} -> Error: {e}")

        # Save page source for inspection
        print("\n=== SAVING PAGE SOURCE ===")
        with open("justdial_page_debug.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("Saved to: justdial_page_debug.html")

        # Print page source snippet
        print("\n=== PAGE SOURCE SNIPPET (first 2000 chars) ===")
        print(driver.page_source[:2000])

    print("\n\nPress Enter to close browser...")
    input()

except Exception as e:
    print(f"\n\nError: {e}")
    import traceback
    traceback.print_exc()
finally:
    driver.quit()

import asyncio
from playwright.sync_api import sync_playwright

TARGET_URLS = [
    "https://liquicity.com/resale/?p=/resale/a49pr/2ab7ve/2ae8sf",
    "https://liquicity.com/resale/?p=/resale/a49pr/2ab7ve/2dnsfv",
    "https://liquicity.com/resale/?p=/resale/a49pr/2ab7ve/2dj889"
]

def check_tickets():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for url in TARGET_URLS:
            print(f"Loading {url}...")
            try:
                # Wait for the network to be mostly idle so JS finishes
                page.goto(url, wait_until="domcontentloaded", timeout=30000)
                page.wait_for_timeout(5000)
                page.screenshot(path="debug.png")
                print(page.title)
                print(page.inner_text("body")[:500])
               
                
                # Wait a bit more just in case
                page.wait_for_timeout(3000)

                content = page.content()

                if "available" in content.lower():
                    print("Tickets might be available!")
                else:
                    print("No tickets found.")

            except Exception as e:
                print(f"Error loading {url}: {e}")

        browser.close()

if __name__ == "__main__":
    check_tickets()

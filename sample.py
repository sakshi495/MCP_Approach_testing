from playwright.sync_api import sync_playwright

def take_screenshot(url, save_path):
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)  
        page = browser.new_page()

        # Open the website
        page.goto(url)

        # Take screenshot
        page.screenshot(path=save_path)

        print(f"Screenshot saved at {save_path}")

        browser.close()


if __name__ == "__main__":
    take_screenshot("https://www.hardees.com/locations", "ss.png")


from playwright.sync_api import sync_playwright, TimeoutError

URL = "https://fonoteca-jesuslara.streamlit.app"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    try:
        page.goto(URL, wait_until="domcontentloaded", timeout=60000)

        # Check if the app is sleeping
        wake = page.get_by_text("get this app back up", exact=False)

        if wake.count() > 0 and wake.first.is_visible():
            print("App is asleep. Waking up...")
            wake.first.click()

        # Wait for the Streamlit app
        page.locator('[data-testid="stAppViewContainer"]').wait_for(
            state="visible", timeout=120000
        )

        print("App is ready!")
        print("Title:", page.title())

    except TimeoutError:
        print("App failed to load.")

    finally:
        browser.close()

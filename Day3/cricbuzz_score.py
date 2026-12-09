
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.cricbuzz.com/live-cricket-scores/169743/rsaw-vs-indw-one-off-test-india-women-tour-of-south-africa-2026")

        
    page.wait_for_selector("#miniscore-branding-container")

    score = page.locator("#miniscore-branding-container").inner_text()

    print(score)

    page.screenshot(path="score.png")

    browser.close()

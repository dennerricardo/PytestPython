import time
from playwright.sync_api import Page, expect, Playwright


def test_playwrightBasics(playwright):
    browser = playwright.chromium.launch(headless=False)
    # browser.new_context() #do some operation, login ->
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://playwright.dev/python/docs/intro")

#chromium headless mode, 1 single context
def test_playwrightShorCut(page: Page):
    page.goto("https://playwright.dev/python/docs/intro")


#-- #terms, text-info tagName
def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning123")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    #Incorrect username/password  - assertion
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    # time.sleep(5)


def test_fireforBrowser(playwright: Playwright):
    firefoxBrowser = playwright.firefox.launch(headless=False)
    page = firefoxBrowser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning123")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    # Incorrect username/password  - assertion
    # expect(page.get_by_text("Incorrect username/password.")).to_be_visible()


import time

from playwright.sync_api import Page, expect


def test_UIValidationDynamicScript(page: Page):
    #Iphone X, Nokia Edge -> veirfy 2 items are showing in cart.

    page.goto("https://rahulshettyacademy.com/loginpagePractise")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct  = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.locator("button").click()
    nokiaProduct  = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.locator("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    time.sleep(2)


def test_childWindowhandle(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise")

    with page.expect_popup() as newPage_info:
        #step1


        #step2
        page.locator(".blinkingText").filter(has_text="Free Access to InterviewQues/ResumeAssistance/Material").click() #new page
        childPage = newPage_info.value
        text = childPage.locator(".red").text_content()

        words = text.split("at")
        email = words[1].strip().split(" ")[0]

        assert email == "mentor@rahulshettyacademy.com"
        print(email)








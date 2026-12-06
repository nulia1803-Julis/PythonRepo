from playwright.sync_api import sync_playwright

from KeremD.Basic.playwriight_training.utils import utils

utils = utils()
utils.start_test("https://www.saucedemo.com/")
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")
    user =page.locator("[id='user-name']")
    user.fill("standard_user")
    password= page.locator("[id='password']")
    password. fill("secret_sauce")
    # get locator by name even we by ID for training only
    # login_button = page.locator("[name='login-button']")
    login_button = page.get_by_text("Login")
    login_button.click()

    current_url = page.url

    assert current_url == "https://www.saucedemo.com/inventory.html", "Login failed due to incorrect URL"


utils.end_test()
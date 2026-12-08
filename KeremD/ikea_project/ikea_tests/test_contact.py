

from playwright.sync_api import expect
from ikea_pages.contact_page import ContactPage


class TestContact:

    def test_contact_us(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.ikea.com/us/en/")

        contact_page = ContactPage(page)
        contact_page.click_contact_us()

        expect(page).to_have_url("https://www.ikea.com/us/en/customer-service/contact-us/")
        expect(page.get_by_role("heading", name="Contact us")).to_be_visible()

        page.wait_for_timeout(3000)
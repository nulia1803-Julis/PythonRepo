

from playwright.sync_api import expect

from globals import URL
from ikea_pages.contact_us_page import ContactPage


class TestContact:

    def test_contact_us(self, setup_playwright):
        page = setup_playwright
        page.goto(URL)

        contact_page = ContactPage(page)
        contact_page.click_contact_us()

        # Verifies that the user is redirected to the Contact Us page.
        expect(page).to_have_url("https://www.ikea.com/us/en/customer-service/contact-us/")

        # Verifies that the Contact Us heading is visible.
        expect(page.get_by_role("heading", name="Contact us")).to_be_visible()

        page.wait_for_timeout(3000)
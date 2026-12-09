from globals import URL
from ikea_pages.home_page import HomePage


class TestHomePage:
    def test_ikea_logo_returns_home(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.ikea.com/us/en/cat/products-products/")

        # Verifies that the Products page URL is correct.
        assert page.url == "https://www.ikea.com/us/en/cat/products-products/"

        # Clicks the IKEA logo and waits for the home page to load.
        home_page = HomePage(page)
        home_page.click_ikea_logo()

        page.wait_for_url(URL)
        assert page.url == URL
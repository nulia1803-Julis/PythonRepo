from ikea_pages.home_page import HomePage


class TestHomePage:
    def test_ikea_logo_returns_home(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.ikea.com/us/en/cat/products-products/")

        assert page.url == "https://www.ikea.com/us/en/cat/products-products/"

        home_page = HomePage(page)
        home_page.click_ikea_logo()

        page.wait_for_url("https://www.ikea.com/us/en/")
        assert page.url == "https://www.ikea.com/us/en/"
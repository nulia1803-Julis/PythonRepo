from ikea_pages.store_search_page import StorePage


class TestStore:

    def test_search_by_location(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.ikea.com/us/en/")

        store_page = StorePage(page)
        store_page.select_store()
        store_page.search_store()

        assert "Miami" in page.locator("body").inner_text()
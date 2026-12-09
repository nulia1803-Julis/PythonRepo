from globals import URL
from ikea_pages.store_search_page import StorePage


class TestStore:

    def test_search_by_location(self, setup_playwright):
        page = setup_playwright
        page.goto(URL)

        # Selects the store option and searches for stores in Miami.
        store_page = StorePage(page)
        store_page.select_store()
        store_page.search_store()

        # Verifies that Miami appears on the page.
        assert "Miami" in page.locator("body").inner_text()
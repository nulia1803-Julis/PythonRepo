from playwright.sync_api import expect

from globals import URL
from ikea_pages.search_page import SearchPage


class TestSearch:
    def test_search_product(self, setup_playwright):
        page = setup_playwright
        page.goto(URL, wait_until="domcontentloaded")

        # Accepts cookies if the button is visible.
        accept_btn = page.get_by_role("button", name="Accept")
        if accept_btn.is_visible():
            accept_btn.click()

        # Searches for the BILLY bookcase product.
        search_page = SearchPage(page)
        search_page.search_product("BILLY bookcase")

        # Verifies that the search results have finished loading.
        expect(page.get_by_text("Loading search results").first).to_be_hidden()

        # Verifies that BILLY appears in the search results.
        expect(page.locator("body")).to_contain_text("BILLY")

        # Verifies that only one search box exists on the page.
        assert search_page.search_box.count() == 1
from playwright.sync_api import expect
from ikea_pages.search_page import SearchPage


class TestSearch:
    def test_search_product(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.ikea.com/us/en/", wait_until="domcontentloaded")

        accept_btn = page.get_by_role("button", name="Accept")
        if accept_btn.is_visible():
            accept_btn.click()

        search_page = SearchPage(page)
        search_page.search_product("BILLY bookcase")

        expect(page.get_by_text("Loading search results").first).to_be_hidden(timeout=15000)
        expect(page.locator("body")).to_contain_text("BILLY", timeout=15000)

        expect(search_page.search_box).to_have_count(1)
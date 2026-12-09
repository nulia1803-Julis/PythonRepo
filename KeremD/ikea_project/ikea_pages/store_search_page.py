from playwright.sync_api import expect


class StorePage:

    def __init__(self, page):
        self.page = page

    def select_store(self):
        # Clicks on the Select store option.
        self.page.get_by_text("Select store").click()

    def search_store(self):
        # Locates the store search box using its ID.
        search = self.page.locator("#lower-funnel-fragments-store-search")

        # Verifies that the search box is visible and enabled.
        expect(search).to_be_visible()
        expect(search).to_be_enabled()

        # Enters Miami and clicks the search button.
        search.fill("Miami")

        self.page.get_by_role("button", name="Search by location").click()
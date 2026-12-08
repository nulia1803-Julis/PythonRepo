from playwright.sync_api import expect


class StorePage:

    def __init__(self, page):
        self.page = page

    def select_store(self):
        self.page.get_by_text("Select store").click()

    def search_store(self):
        search = self.page.locator("#lower-funnel-fragments-store-search")

        expect(search).to_be_visible()
        expect(search).to_be_enabled()

        search.fill("Miami")

        self.page.get_by_role("button", name="Search by location").click()
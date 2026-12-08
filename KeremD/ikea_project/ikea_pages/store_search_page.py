class StorePage:
    def __init__(self, page):
        self.page = page

    def select_store(self):
        self.page.get_by_text("Select store").click()

    def search_by_location(self):
        self.page.locator("#lower-funnel-fragments-store-search").fill("Miami")

    def search_store(self):
        search = self.page.locator("#lower-funnel-fragments-store-search")
        search.wait_for(state="visible")
        self.page.wait_for_function(
            "() => !document.querySelector('#lower-funnel-fragments-store-search').disabled"
        )
        search.fill("Miami")
        self.page.get_by_role("button", name="Search by location").click()
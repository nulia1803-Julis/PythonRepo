class SearchPage:
    def __init__(self, page):
        self.page = page
        self.search_box = page.get_by_placeholder("What are you looking for?")

    def search_product(self, product_name):
        self.search_box.fill(product_name)
        self.search_box.press("Enter")
        self.page.wait_for_timeout(1000)

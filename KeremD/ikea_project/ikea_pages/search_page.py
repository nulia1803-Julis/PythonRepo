class SearchPage:
    def __init__(self, page):
        self.page = page
        # Locates the search box using its placeholder text.
        self.search_box = page.get_by_placeholder("What are you looking for?")

    def search_product(self, product_name):
        # Enters the product name and presses Enter to perform the search.
        self.search_box.fill(product_name)
        self.search_box.press("Enter")
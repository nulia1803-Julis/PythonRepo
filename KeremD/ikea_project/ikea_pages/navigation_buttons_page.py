class NavigationPage:
    def __init__(self, page):
        self.page = page
        # Locates the navigation buttons by their exact text.
        self.products_button = page.get_by_text("Products", exact=True)
        self.rooms_button = page.get_by_text("Rooms", exact=True)
        self.deals_button = page.get_by_text("Deals", exact=True)
        self.design_button = page.get_by_text("Design & ideas", exact=True)
        self.services_button = page.get_by_text("Services", exact=True)

    def check_navigation_buttons(self):
        # Verifies that the navigation buttons appear on the page.
        assert self.products_button.count() == 1
        assert self.rooms_button.count() == 1
        assert self.deals_button.count() >= 1
        assert self.design_button.count() == 1
        assert self.services_button.count() == 1


class HomePage:
    def __init__(self, page):
        self.page = page

    def click_ikea_logo(self):
        # Finds the IKEA logo using its CSS selector and clicks on it.
        self.page.locator(".hnf-navbar__logo a").click()


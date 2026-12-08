

class HomePage:
    def __init__(self, page):
        self.page = page

    def click_ikea_logo(self):
        self.page.locator(".hnf-navbar__logo a").click()


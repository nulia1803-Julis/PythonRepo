class ContactPage:
    def __init__(self, page):
        self.page = page

    def click_contact_us(self):
        self.page.get_by_text("Contact us", exact=True).click()
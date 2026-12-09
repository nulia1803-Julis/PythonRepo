class ContactPage:
    def __init__(self, page):
        self.page = page

    def click_contact_us(self):
        # Finds the exact text "Contact us" and clicks on it.
        self.page.get_by_text("Contact us", exact=True).click()
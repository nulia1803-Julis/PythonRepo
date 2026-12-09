from globals import URL
from ikea_pages.navigation_buttons_page import NavigationPage


class TestNavigation:
    def test_navigation_buttons(self, setup_playwright):
        page = setup_playwright
        page.goto(URL)

        # Checks that all navigation buttons are displayed on the page.
        navigation_page = NavigationPage(page)
        navigation_page.check_navigation_buttons()
from ikea_pages.navigation_page import NavigationPage


class TestNavigation:
    def test_navigation_buttons(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.ikea.com/us/en/")

        navigation_page = NavigationPage(page)
        navigation_page.check_navigation_buttons()
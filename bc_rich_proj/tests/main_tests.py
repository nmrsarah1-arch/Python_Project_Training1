from pages.main_page import MainPage

class TestMain():

    def test_shop_guitars_button(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.bcrich.com/")

        main_page = MainPage(page)
        main_page.click_shop_guitars()

        assert page.get_by_role("heading", name="Guitars").is_visible(), "Guitars page did not open"

    def test_logo_takes_to_homepage(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.bcrich.com/")

        main_page = MainPage(page)
        main_page.click_shop_guitars()
        main_page.click_logo()

        assert page.get_by_text("BUILT TO BE PLAYED LOUD").is_visible(), "Logo did not return to homepage"

    def test_search_acoustic(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.bcrich.com/")

        main_page = MainPage(page)
        main_page.search_product("acoustic")

        results_count = page.get_by_text("72 items").first
        results_count.wait_for(state="visible")
        assert results_count.is_visible(), "72 items is not visible"

    def test_menu_items_visible(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.bcrich.com/")

        main_page = MainPage(page)
        visible_items = main_page.get_visible_menu_items()
        exp_items = ["Guitars", "Basses", "Acoustic", "Parts", "Accessories", "Custom Shop", "Dealers", "Serial Decoder"]

        assert len(visible_items) == 8, "Not all menu items are visible"
        assert exp_items == visible_items, "Not all menu items are visible"

    def test_dealer_not_found(self, setup_playwright):
        page = setup_playwright
        page.goto("https://www.bcrich.com/")

        main_page = MainPage(page)
        main_page.search_dealer("zzzzzzzzzzzz")

        not_found = page.get_by_text("We couldn’t recognize that address. Try another search.")
        not_found.wait_for(state="visible")
        assert not_found.is_visible(), "Not found message is not visible"





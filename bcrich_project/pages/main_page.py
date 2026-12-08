class MainPage:
    def __init__(self, page):
        self.page = page

    def click_shop_guitars(self):
        shop_button = self.page.locator("[class='btn btn-acid btn-lg']")
        shop_button.click()

    def click_logo(self):
        logo = self.page.locator("[class='nav-logo']")
        logo.click()

    def search_product(self, search_text):
        self.page.locator("[class='ic']").first.click()
        search_bar = self.page.locator("[id='SearchPageInput--AMVlVeWVVM0hSRDQ3W__search']")
        search_bar.wait_for(state="visible")
        search_bar.fill(search_text)
        search_bar.press("Enter")

        results_count = self.page.get_by_text("72 items").first
        results_count.wait_for(state="visible")
        text = results_count.inner_text()
        return int(text.split()[0])

    def get_visible_menu_items(self):
        menu_items = [
            "Guitars",
            "Basses",
            "Acoustic",
            "Parts",
            "Accessories",
            "Custom Shop",
            "Dealers",
            "Serial Decoder"
        ]
        visible_items = []
        for item in menu_items:
            links = self.page.get_by_role("link", name=item).all()
            for link in links:
                if link.is_visible():
                    visible_items.append(item)
                    break
        return visible_items

    def search_dealer(self, place):
        self.page.locator("a.nav-top-link", has_text="Dealers").first.click()

        search_bar = self.page.locator("[id='stockists-map-search-AVVpFQ1FpSmZLbnVUZ__stockist_maps_stockists_map_C8H8a8']")
        search_bar.wait_for(state="visible")
        search_bar.fill(place)

        self.page.locator("[class='stockists-map__search-icon']").click()
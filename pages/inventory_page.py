from decimal import Decimal

from pages.base_page import BasePage

SORT_OPTIONS = {
    "name_asc": "az",
    "name_desc": "za",
    "price_asc": "lohi",
    "price_desc": "hilo",
}


class InventoryPage(BasePage):
    path = "/inventory.html"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.title = page.locator(".title")
        self.inventory_list = page.locator(".inventory_list")
        self.item_names = page.locator(".inventory_item_name")
        self.item_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")

    # --- product actions -------------------------------------------------
    def add_to_cart(self, product_slug: str):
        self.page.locator(f"#add-to-cart-{product_slug}").click()

    def remove_from_cart(self, product_slug: str):
        self.page.locator(f"#remove-{product_slug}").click()

    def price_of(self, product_name: str) -> Decimal:
        item = self.page.locator(".inventory_item").filter(has_text=product_name)
        return _to_decimal(item.locator(".inventory_item_price").inner_text())

    # --- sorting ---------------------------------------------------------
    def sort_by(self, option_key: str):
        self.sort_dropdown.select_option(SORT_OPTIONS[option_key])

    def all_prices(self) -> list[Decimal]:
        self.item_prices.first.wait_for()
        return [_to_decimal(p) for p in self.item_prices.all_inner_texts()]

    def all_names(self) -> list[str]:
        self.item_names.first.wait_for()
        return self.item_names.all_inner_texts()

    # --- navigation ------------------------------------------------------
    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.menu_button.click()
        self.logout_link.click()


def _to_decimal(text: str) -> Decimal:
    """'$29.99' or 'Item total: $29.99' -> Decimal('29.99')."""
    return Decimal(text.split("$")[-1].strip())

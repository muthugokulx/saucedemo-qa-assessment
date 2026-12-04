from pages.base_page import BasePage


class CartPage(BasePage):
    path = "/cart.html"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".cart_item .inventory_item_name")
        self.checkout_button = page.locator("#checkout")
        self.continue_shopping_button = page.locator("#continue-shopping")

    def remove(self, product_slug: str):
        self.page.locator(f"#remove-{product_slug}").click()

    def names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def checkout(self):
        self.checkout_button.click()

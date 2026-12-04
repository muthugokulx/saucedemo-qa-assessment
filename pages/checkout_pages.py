from decimal import Decimal

from pages.base_page import BasePage
from pages.inventory_page import _to_decimal


class CheckoutInfoPage(BasePage):
    path = "/checkout-step-one.html"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.cancel_button = page.locator("#cancel")
        self.error_message = page.locator("[data-test='error']")

    def fill(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)

    def submit(self, first: str, last: str, postal: str):
        self.fill(first, last, postal)
        self.continue_button.click()


class CheckoutOverviewPage(BasePage):
    path = "/checkout-step-two.html"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.item_total_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")
        self.finish_button = page.locator("#finish")
        self.cancel_button = page.locator("#cancel")

    def item_total(self) -> Decimal:
        return _to_decimal(self.item_total_label.inner_text())

    def tax(self) -> Decimal:
        return _to_decimal(self.tax_label.inner_text())

    def total(self) -> Decimal:
        return _to_decimal(self.total_label.inner_text())

    def finish(self):
        self.finish_button.click()


class CheckoutCompletePage(BasePage):
    path = "/checkout-complete.html"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.complete_header = page.locator(".complete-header")
        self.back_home_button = page.locator("#back-to-products")

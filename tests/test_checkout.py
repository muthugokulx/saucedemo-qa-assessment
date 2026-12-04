import pytest
from playwright.sync_api import expect

BACKPACK = ("sauce-labs-backpack", "Sauce Labs Backpack")
BIKE_LIGHT = ("sauce-labs-bike-light", "Sauce Labs Bike Light")


def test_tc12_full_checkout_total_and_empty_cart(
    logged_in,
    cart_page,
    checkout_info_page,
    checkout_overview_page,
    checkout_complete_page,
    settings,
):
    expected_item_total = logged_in.price_of(BACKPACK[1]) + logged_in.price_of(BIKE_LIGHT[1])
    logged_in.add_to_cart(BACKPACK[0])
    logged_in.add_to_cart(BIKE_LIGHT[0])
    logged_in.open_cart()
    cart_page.checkout()

    customer = settings.checkout_customer
    checkout_info_page.submit(customer["first_name"], customer["last_name"], customer["postal_code"])

    item_total = checkout_overview_page.item_total()
    tax = checkout_overview_page.tax()
    total = checkout_overview_page.total()
    assert item_total == expected_item_total, "item total != sum of product prices"
    assert total == item_total + tax, f"total {total} != {item_total} + {tax}"

    checkout_overview_page.finish()
    expect(checkout_complete_page.complete_header).to_have_text("Thank you for your order!")
    expect(logged_in.cart_badge).to_be_hidden()

    cart_page.open()
    expect(cart_page.cart_items).to_have_count(0)


@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        pytest.param("", "Tester", "641001", "Error: First Name is required", id="TC13-missing-first-name"),
        pytest.param("Muthu", "", "641001", "Error: Last Name is required", id="TC14-missing-last-name"),
        pytest.param("Muthu", "Tester", "", "Error: Postal Code is required", id="TC15-missing-postal-code"),
    ],
)
def test_tc13_tc15_missing_checkout_field_shows_error(
    logged_in, cart_page, checkout_info_page, checkout_overview_page, first, last, postal, expected_error
):
    logged_in.add_to_cart(BACKPACK[0])
    logged_in.open_cart()
    cart_page.checkout()

    checkout_info_page.submit(first, last, postal)

    expect(checkout_info_page.error_message).to_have_text(expected_error)
    expect(checkout_info_page.page).to_have_url(checkout_info_page.url)


def test_tc16_cancel_on_overview_does_not_place_order(
    logged_in, cart_page, checkout_info_page, checkout_overview_page, settings
):
    logged_in.add_to_cart(BACKPACK[0])
    logged_in.open_cart()
    cart_page.checkout()
    customer = settings.checkout_customer
    checkout_info_page.submit(customer["first_name"], customer["last_name"], customer["postal_code"])

    checkout_overview_page.cancel_button.click()

    expect(logged_in.page).to_have_url(logged_in.url)
    expect(logged_in.cart_badge).to_have_text("1")

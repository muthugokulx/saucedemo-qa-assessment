from playwright.sync_api import expect

BACKPACK = ("sauce-labs-backpack", "Sauce Labs Backpack")
BIKE_LIGHT = ("sauce-labs-bike-light", "Sauce Labs Bike Light")


def test_tc10_add_two_items_remove_one_updates_badge_and_cart(logged_in, cart_page):
    logged_in.add_to_cart(BACKPACK[0])
    logged_in.add_to_cart(BIKE_LIGHT[0])
    expect(logged_in.cart_badge).to_have_text("2")

    logged_in.remove_from_cart(BACKPACK[0])
    expect(logged_in.cart_badge).to_have_text("1")

    logged_in.open_cart()
    expect(cart_page.cart_items).to_have_count(1)
    assert cart_page.names() == [BIKE_LIGHT[1]]


def test_tc11_remove_last_item_in_cart_hides_badge(logged_in, cart_page):
    logged_in.add_to_cart(BACKPACK[0])
    logged_in.open_cart()

    cart_page.remove(BACKPACK[0])

    expect(cart_page.cart_items).to_have_count(0)
    expect(logged_in.cart_badge).to_be_hidden()

import pytest
from playwright.sync_api import expect


def test_tc20_products_page_by_url_after_logout_is_blocked(logged_in, login_page):
    logged_in.logout()
    expect(login_page.login_button).to_be_visible()

    logged_in.open()  # type /inventory.html directly

    expect(login_page.page).to_have_url(login_page.url)
    expect(login_page.error_message).to_contain_text(
        "You can only access '/inventory.html' when you are logged in"
    )
    expect(logged_in.inventory_list).to_be_hidden()


@pytest.mark.parametrize(
    "path",
    [
        pytest.param("/cart.html", id="TC21-cart"),
        pytest.param("/checkout-step-two.html", id="TC21-checkout-overview"),
    ],
)
def test_tc21_inner_pages_by_url_without_login_are_blocked(page, login_page, settings, path):
    page.goto(f"{settings.base_url}{path}")

    expect(login_page.page).to_have_url(login_page.url)
    expect(login_page.error_message).to_contain_text("when you are logged in")

"""Fixtures. Every test gets a fresh browser context from pytest-playwright's `page`
fixture, so tests share no cookies or cart state and can run in any order."""
import pytest

from config.settings import load_settings
from pages.cart_page import CartPage
from pages.checkout_pages import (
    CheckoutCompletePage,
    CheckoutInfoPage,
    CheckoutOverviewPage,
)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings():
    return load_settings()


@pytest.fixture
def login_page(page, settings):
    return LoginPage(page, settings.base_url).open()


@pytest.fixture
def inventory_page(page, settings):
    return InventoryPage(page, settings.base_url)


@pytest.fixture
def cart_page(page, settings):
    return CartPage(page, settings.base_url)


@pytest.fixture
def checkout_info_page(page, settings):
    return CheckoutInfoPage(page, settings.base_url)


@pytest.fixture
def checkout_overview_page(page, settings):
    return CheckoutOverviewPage(page, settings.base_url)


@pytest.fixture
def checkout_complete_page(page, settings):
    return CheckoutCompletePage(page, settings.base_url)


@pytest.fixture
def logged_in(login_page, inventory_page, settings):
    """Standard user logged in and on the products page."""
    login_page.login(settings.users["standard"], settings.password)
    inventory_page.inventory_list.wait_for()
    return inventory_page

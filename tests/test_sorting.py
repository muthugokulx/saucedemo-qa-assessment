import pytest


@pytest.mark.parametrize(
    "option, descending",
    [
        pytest.param("price_asc", False, id="TC07-price-low-to-high"),
        pytest.param("price_desc", True, id="TC08-price-high-to-low"),
    ],
)
def test_tc07_tc08_sort_by_price_orders_whole_list(logged_in, option, descending):
    logged_in.sort_by(option)

    prices = logged_in.all_prices()
    assert len(prices) == 6, f"expected 6 products, got {len(prices)}"
    # Compare the entire list, not just the first item.
    assert prices == sorted(prices, reverse=descending), f"unsorted: {prices}"


def test_tc09_sort_by_name_z_to_a(logged_in):
    logged_in.sort_by("name_desc")

    names = logged_in.all_names()
    assert names == sorted(names, reverse=True), f"unsorted: {names}"

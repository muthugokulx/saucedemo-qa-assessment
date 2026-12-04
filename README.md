# Harvee QA Assessment – Sauce Demo "Shop and Check Out"

Manual suite (A1) and Playwright + Python automation suite (A2) for the Sauce Demo store, plus Section B answers.

| File | Contents |
|------|----------|
| `MANUAL_TEST_SUITE.md` | A1: questions and assumptions, 25 test cases, exploratory charter, strategy |
| `tests/`, `pages/`, `config/` | A2: automation suite (pytest + Playwright, Page Object Model) |
| `ANSWERS.md` | Section B answers (B1–B4) |
| `AI_USAGE.md` | Where an AI assistant was used and what I checked or changed |

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
export SAUCE_PASSWORD=<shared password from the Sauce Demo login page>   # Windows: set SAUCE_PASSWORD=...
```

The base URL and user names are in `config/settings.json`. `BASE_URL` can be overridden with an environment variable. The password is only read from the `SAUCE_PASSWORD` environment variable and is never written in the code.

## Run

```bash
pytest                              # headless Chromium
pytest --headed                     # watch the browser
pytest -n auto                      # run in parallel (pytest-xdist)
pytest --browser firefox            # other browser
pytest -k tc12                      # one manual case ID
```

Output:
- HTML report: `reports/report.html`
- JUnit XML: `reports/junit.xml`
- Failure screenshots: `test-results/<test-name>/test-failed-1.png`

Each test gets its own fresh browser context, so tests share no cookies or cart state and can run alone, in any order or in parallel. There are no fixed sleeps. The suite relies on Playwright's auto-waiting and web-first `expect` assertions.

## Manual → automated mapping

| Manual ID | Title | Automated test |
|-----------|-------|----------------|
| TC01 | Standard user logs in | `tests/test_login.py::test_tc01_standard_user_logs_in` |
| TC02 | Locked-out user is blocked | `tests/test_login.py::test_tc02_locked_out_user_sees_error` |
| TC03 | Wrong password rejected | `tests/test_login.py::test_tc03_wrong_password_sees_error` |
| TC04 | Empty username and password | Manual only |
| TC05 | Username with spaces | Manual only (pending PO answer) |
| TC06 | Product list displays correctly | Manual only |
| TC07 | Sort price low to high | `tests/test_sorting.py::test_tc07_tc08_sort_by_price_orders_whole_list[TC07-price-low-to-high]` |
| TC08 | Sort price high to low | `tests/test_sorting.py::test_tc07_tc08_sort_by_price_orders_whole_list[TC08-price-high-to-low]` |
| TC09 | Sort name Z to A | `tests/test_sorting.py::test_tc09_sort_by_name_z_to_a` |
| TC10 | Add two, remove one | `tests/test_cart.py::test_tc10_add_two_items_remove_one_updates_badge_and_cart` |
| TC11 | Remove last item | `tests/test_cart.py::test_tc11_remove_last_item_in_cart_hides_badge` |
| TC12 | Full checkout, totals, empty cart | `tests/test_checkout.py::test_tc12_full_checkout_total_and_empty_cart` |
| TC13 | Missing first name | `tests/test_checkout.py::test_tc13_tc15_missing_checkout_field_shows_error[TC13-missing-first-name]` |
| TC14 | Missing last name | `tests/test_checkout.py::test_tc13_tc15_missing_checkout_field_shows_error[TC14-missing-last-name]` |
| TC15 | Missing postal code | `tests/test_checkout.py::test_tc13_tc15_missing_checkout_field_shows_error[TC15-missing-postal-code]` |
| TC16 | Cancel on overview | `tests/test_checkout.py::test_tc16_cancel_on_overview_does_not_place_order` |
| TC17 | Long / special input | Manual only (pending PO answer) |
| TC18 | Cart kept after re-login | Manual only (pending PO answer) |
| TC19 | Continue Shopping usability | Manual only |
| TC20 | Products page by URL after logout | `tests/test_security.py::test_tc20_products_page_by_url_after_logout_is_blocked` |
| TC21 | Inner pages by URL without login | `tests/test_security.py::test_tc21_inner_pages_by_url_without_login_are_blocked` (2 params) |
| TC22 | Mobile width and other browsers | Manual only (suite can also run with `--browser`) |
| TC23 | Keyboard-only checkout | Manual only |
| TC24 | Labels, alt text, contrast | Manual only (axe scan candidate) |
| TC25 | Script injection in fields | Manual only |

## Growing to 200 tests

At 200 tests the structure stays the same, but I would add four things. First, test data and users move into fixtures and factories. Login is done once per worker by saving `storage_state`, so most tests start already logged in instead of repeating the UI login. Second, page objects are split into components (header, cart badge, product card) so a UI change is fixed in one place. Tests are tagged (`smoke`, `regression`, `checkout`…) so CI runs a 5-minute smoke on every pull request and the full suite nightly. Third, the suite runs in parallel with `pytest -n auto`, sharded across CI jobs and browsers. Reports, traces and screenshots are uploaded as artifacts (see `.github/workflows/tests.yml`). Fourth, rules like totals, validation and sorting move down to API or unit tests where possible, so the UI layer stays focused on end-to-end journeys. Flaky tests are quarantined with a ticket and fixed instead of retried silently.

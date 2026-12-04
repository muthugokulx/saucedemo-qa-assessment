# A1 – Manual Test Suite: Shop and Check Out (Sauce Demo)

**Use case:** As a registered customer, I want to log in, browse and sort products, add them to my cart and check out, so that I can place an order.

## 1. Questions for the product owner and working assumptions

| # | Question | Assumption I test against (no answer received) |
|---|----------|------------------------------------------------|
| Q1 | Is the postal code checked against a format (length, digits only, country)? | No format rule. Any non-empty value is accepted. Odd values are logged as observations, not defects. |
| Q2 | What is the tax rule and how is it rounded? | Tax is a fixed rate on the item total, rounded to 2 decimals. Total = item total + tax, to the cent. |
| Q3 | Should the cart survive logout and log back in? | Yes. The cart is kept per user. If it isn't, I raise a question, not a defect. |
| Q4 | Are there length or character limits on first name, last name and postal code? | No limits defined. Long or special-character input must be accepted or rejected cleanly, with no crash, layout break or script execution. |
| Q5 | Which browsers and screen sizes must be supported? | Latest Chrome (primary), Firefox and Safari. Mobile width 375 px. |
| Q6 | Which accessibility standard applies? | WCAG 2.1 AA: keyboard-only use, labelled fields, readable error messages. |
| Q7 | Should the chosen sort order be kept after leaving the products page? | Not required. It resets to Name (A to Z). |
| Q8 | Are the "known problem" users in scope for release sign-off? | No. They are used for exploratory testing only (see the charter below). |

## 2. Test cases

Users: `standard_user`, `locked_out_user`, `problem_user`. The password is the shared one shown on the login page.

| ID | Area | Type | Title | Pre-conditions | Steps | Test data | Expected result | Priority | Automate? (Yes/No) and why |
|----|------|------|-------|----------------|-------|-----------|-----------------|----------|----------------------------|
| TC01 | Login | Positive | Standard user logs in | On login page | 1. Enter username and password 2. Click Login | standard_user | Products page shown with 6 products | P1 | Yes – smoke test on every build |
| TC02 | Login | Negative | Locked-out user is blocked | On login page | 1. Enter locked-out user 2. Click Login | locked_out_user | Error "Sorry, this user has been locked out." Stays on the login page | P1 | Yes – business rule, stable message |
| TC03 | Login | Negative | Wrong password rejected | On login page | 1. Valid username, wrong password 2. Login | standard_user / wrong_password | Error "Username and password do not match…" | P1 | Yes – cheap, high value |
| TC04 | Login | Negative | Empty username and password | On login page | 1. Leave both empty 2. Click Login | – | Error "Username is required" | P2 | No – validation better covered at unit/API level, low risk |
| TC05 | Login | Boundary | Username with leading/trailing spaces | On login page | 1. Enter " standard_user " 2. Login | spaces around name | Behaviour matches PO answer (trim or reject), with a clear message | P3 | No – expected result depends on Q4 |
| TC06 | Products | Positive | Product list displays correctly | Logged in | 1. View products page | – | 6 products, each with image, name, description, price, Add to cart button | P2 | No – visual check; better as visual regression later |
| TC07 | Sorting | Positive | Sort by price low to high | Logged in | 1. Select "Price (low to high)" | – | Every price is ≥ the one before it (whole list) | P1 | Yes – core rule, known regression area (see B3) |
| TC08 | Sorting | Positive | Sort by price high to low | Logged in | 1. Select "Price (high to low)" | – | Every price is ≤ the one before it (whole list) | P1 | Yes – same as TC07 |
| TC09 | Sorting | Positive | Sort by name Z to A | Logged in | 1. Select "Name (Z to A)" | – | Names in reverse alphabetical order | P2 | Yes – same data path as TC07 |
| TC10 | Cart | Positive | Add two items, remove one | Logged in, empty cart | 1. Add Backpack 2. Add Bike Light 3. Remove Backpack from products page 4. Open cart | Backpack, Bike Light | Badge 2 then 1. Cart lists only Bike Light | P1 | Yes – badge and cart rules |
| TC11 | Cart | Boundary | Remove last item from cart page | 1 item in cart | 1. Open cart 2. Remove the item | Backpack | Cart empty, badge hidden (not "0") | P2 | Yes – zero boundary of the badge |
| TC12 | Checkout | Positive | Full checkout: totals and empty cart | Logged in, empty cart | 1. Add 2 items 2. Checkout 3. Fill valid info 4. Continue 5. Check totals 6. Finish | Muthu / Tester / 641001 | Item total = sum of prices. Total = item total + tax. "Thank you for your order!" Cart empty | P1 | Yes – the money path |
| TC13 | Checkout | Negative | Missing first name | Item in cart, on checkout info page | 1. Leave first name empty 2. Continue | – / Tester / 641001 | "Error: First Name is required", stays on page | P1 | Yes – parameterized with TC14, TC15 |
| TC14 | Checkout | Negative | Missing last name | As TC13 | 1. Leave last name empty 2. Continue | Muthu / – / 641001 | "Error: Last Name is required" | P1 | Yes – parameterized |
| TC15 | Checkout | Negative | Missing postal code | As TC13 | 1. Leave postal code empty 2. Continue | Muthu / Tester / – | "Error: Postal Code is required" | P1 | Yes – parameterized |
| TC16 | Checkout | Negative | Cancel on overview does not place order | On overview page | 1. Click Cancel | 1 item | Back on products page, item still in cart, no confirmation shown | P2 | Yes – business rule, cheap |
| TC17 | Checkout | Boundary | Long and special-character input | On checkout info page | 1. Enter 100-char names and postal "!@#$%" 2. Continue | 100 × "a", "!@#$%" | Accepted or rejected per Q1/Q4 with no crash or layout break | P3 | No – expected result needs PO answer |
| TC18 | Cart | Positive | Cart kept after logout and login | 1 item in cart | 1. Logout 2. Login again 3. Check badge | Backpack | Badge shows 1 (per assumption Q3) | P3 | No – rule not confirmed yet |
| TC19 | Cart | Usability | Continue Shopping keeps cart and context | 1 item in cart | 1. Open cart 2. Continue Shopping | – | Back on products page, badge unchanged, buttons show "Remove" for added items | P3 | No – judgement on flow and clarity |
| TC20 | Security | Negative | Products page by URL after logout | Logged in | 1. Logout 2. Type /inventory.html | – | Redirected to login with "You can only access '/inventory.html' when you are logged in" | P1 | Yes – access control rule |
| TC21 | Security | Negative | Inner pages by URL without login | Fresh browser, not logged in | 1. Open /cart.html 2. Open /checkout-step-two.html | – | Redirected to login with error each time | P1 | Yes – extends TC20 cheaply |
| TC22 | Browser / screen | Compatibility | Full flow on mobile width and other browsers | – | 1. Run TC12 flow at 375 × 667 2. Repeat on Firefox and Safari | – | No overlap or cut-off. Menu, sort and buttons usable | P2 | No – visual judgement. Automated suite can also run with `--browser firefox` |
| TC23 | Accessibility | Usability | Keyboard-only checkout | – | 1. Complete TC12 using only Tab/Enter/Space | – | Every control reachable, focus always visible, logical order | P2 | No – needs a human |
| TC24 | Accessibility | Compliance | Labels, alt text, contrast, errors announced | – | 1. Scan pages with axe / screen reader | – | Fields labelled, images have alt text, AA contrast, errors announced | P2 | No for now – candidate for an axe scan in CI |
| TC25 | Security | Negative | Script injection in checkout fields | On checkout info page | 1. Enter `<script>alert(1)</script>` as first name 2. Continue to overview | script string | Shown as plain text or rejected. No script runs | P2 | No – one-off exploratory, low change rate |

## 3. Exploratory charter (15 min) – `problem_user`

- **Mission:** Explore login → browse → sort → cart → checkout as `problem_user` to find where data or behaviour differs from `standard_user`.
- **Areas:** product images and names, sort dropdown, Add/Remove buttons, product detail page, checkout form fields, totals.
- **Heuristics:** compare side by side with standard_user, CRUD on the cart, interrupt the flow (back button, refresh), check that what you typed is what is shown.
- **Time box:** 15 minutes. Session notes: what I tried, bugs, questions, ideas for automation.
- **Watch for:** wrong or duplicated images, sort doing nothing, buttons that don't toggle, fields that don't keep input (e.g. last name), totals that don't match.
- **Output:** bug list with screenshots, plus any checks worth adding to the regression suite.

## 4. Strategy (under 150 words)

I automate at UI level only the journeys and rules a customer feels: login and lock-out, whole-list sorting, cart badge and contents, checkout totals and empty cart, required-field errors, and URL access after logout (15 cases, marked Yes). If the client has an API or unit layer, tax and total calculation, sort logic, field validation and session checks belong there: they are faster, more reliable and cover more data. Visual layout, cross-browser and mobile checks, accessibility and exploratory work on the problem users stay manual for now, with axe scans and visual snapshots as the next step. The biggest remaining risk I would report is that the business rules on postal code format, tax rounding and cart persistence are unconfirmed. Checks against them are assumptions until the product owner answers.

# Section B Answers

## B1. Review of the AI-generated "cart total" test

### Problems found

1. **It doesn't test what its name says.** The test is called "cart total is correct" but never calculates an expected total. `expect(total).toBeTruthy()` passes for any non-empty text: "Total: $0.00", "Total: $NaN" or a wrong amount all pass. It can never catch a pricing bug.
2. **It's not a web-first assertion.** It reads `textContent()` once and asserts on a plain string, so there is no auto-retry. The check also isn't tied to the element being visible.
3. **There's a fixed sleep.** `waitForTimeout(3000)` adds 3 s to every run and is still flaky on a slow day. Playwright actions already auto-wait, so it isn't needed.
4. **The selector is ambiguous.** `text=Add to cart` matches all 6 buttons. `page.click` clicks the first match, so the product depends on the current sort order. Even with a correct assertion, we wouldn't know which price to expect.
5. **Credentials and URL are hardcoded.** The password is committed in the code and the URL can't be pointed at another environment. Both should come from config or environment variables.
6. **There are no checks along the way.** If login fails, the badge doesn't update or Continue doesn't move to the overview, the test fails later with a confusing error, or passes on the wrong page.
7. **It doesn't verify the total.** Item total should equal the price of the product added, and total should equal item total + tax.
8. **Locators are inline.** There are no page objects, so the login and checkout steps will be copied into every test, and one UI change will break many files.
9. **The test data has no meaning.** 'A', 'B', '1' should come from shared test data so the intent is clear.
10. **Small issues:** the snippet has no imports (`test`, `expect`), and money is read as text with no parsing. Comparing prices as floats can give rounding errors, so it should be done in cents.

### Rewritten test (TypeScript, same stack as the original)

```ts
import { test, expect, Page } from '@playwright/test';

const USER = process.env.SAUCE_USER ?? 'standard_user';
const PASSWORD = process.env.SAUCE_PASSWORD!;          // never committed
// baseURL comes from playwright.config.ts (use: { baseURL: process.env.BASE_URL })

const toCents = (text: string) => Math.round(parseFloat(text.split('$')[1]) * 100);

async function login(page: Page) {
  await page.goto('/');
  await page.locator('#user-name').fill(USER);
  await page.locator('#password').fill(PASSWORD);
  await page.locator('#login-button').click();
  await expect(page).toHaveURL(/inventory\.html/);
}

test('checkout total equals item total plus tax', async ({ page }) => {
  await login(page);

  // Pick a specific product, not "the first Add to cart button"
  const backpack = page.locator('.inventory_item').filter({ hasText: 'Sauce Labs Backpack' });
  const productPrice = toCents(await backpack.locator('.inventory_item_price').innerText());
  await backpack.getByRole('button', { name: 'Add to cart' }).click();
  await expect(page.locator('.shopping_cart_badge')).toHaveText('1');   // auto-waits, no sleep

  await page.locator('.shopping_cart_link').click();
  await page.locator('#checkout').click();
  await page.locator('#first-name').fill('Test');
  await page.locator('#last-name').fill('Customer');
  await page.locator('#postal-code').fill('641001');
  await page.locator('#continue').click();
  await expect(page).toHaveURL(/checkout-step-two\.html/);

  const itemTotal = toCents(await page.locator('.summary_subtotal_label').innerText());
  const tax       = toCents(await page.locator('.summary_tax_label').innerText());
  const total     = toCents(await page.locator('.summary_total_label').innerText());

  expect(itemTotal).toBe(productPrice);
  expect(total).toBe(itemTotal + tax);
});
```

In the real repo, `login` and the locators would live in page objects, the same way the Python suite in this repository does it (see `tests/test_checkout.py::test_tc12…`).

---

## B2. Testing an AI feature – CI failure triage bot

The bot reads a failed test log, labels it **product defect / flaky test / environment problem**, and posts the label in Slack.

| # | Check | How I'd build it | Scoring |
|---|-------|------------------|---------|
| 1 | **Accuracy per label** | A golden set of about 200 past failures, each labelled by the QA team, with a balanced mix of the three labels. Report precision and recall for each label, not one overall accuracy number. | **Automatic.** Compare against the golden labels. Release gate, e.g. product-defect recall ≥ 95%. |
| 2 | **Costly mistakes weighted higher** | Calling a real product defect "flaky" is the worst mistake, because a bug gets ignored and reaches production. Calling a flaky test a defect only wastes some time. Track the confusion matrix and give the defect→flaky cell a heavy weight. | **Automatic.** Weighted error score from the confusion matrix. Zero tolerance on P1 defects mislabelled as flaky. |
| 3 | **Failures it has never seen** | Hold back logs with new error types (new service, new exception, truncated or empty log). The bot should say "unsure – needs human review" instead of guessing confidently, and its reason should quote the actual log line. | **Rubric** (1–3 scale): did it abstain correctly, and does its reason match the log? Spot-checked by **human review** each release. |
| 4 | **No secrets leaked into Slack** | Plant fake tokens, passwords, API keys and emails in test logs. Scan every Slack message the bot produces. | **Automatic.** Regex/secret scanner on the output. Any leak fails the release. |

I'd also run each log several times to check the label is **consistent between runs**. That check is automatic: the label should agree across runs.

---

## B3. Defect report

**Title:** [Sorting] "Price (low to high)" lists $29.99 item before $15.99 item – products not in ascending price order

| Field | Value |
|-------|-------|
| Project / Component | Web store / Product listing – Sort |
| Release / Build | 4.2.0 (regression: not seen before 4.2.0) |
| Environment | Test environment (Sauce Demo), Chrome <version> on Windows 11, 1920 × 1080 |
| User | standard_user |
| Reproducibility | 100% – every run since 4.2.0 (manual and automated TC07) |
| Severity | **Major (S2)** |
| Priority | High – fix before release |
| Linked test | TC07 / `test_tc07_tc08_sort_by_price_orders_whole_list[TC07-price-low-to-high]` |

**Steps to reproduce**
1. Open the store and log in as `standard_user`.
2. On the Products page, open the sort dropdown.
3. Select **"Price (low to high)"**.
4. Read the prices from top to bottom.

**Expected result:** Products are listed in ascending price order. Every price is less than or equal to the next one, so the $15.99 item appears before the $29.99 item.

**Actual result:** The $29.99 item is shown above the $15.99 item. The list is not in ascending price order.

**Severity reasoning:** Sorting is a core shopping feature named in the business rules, and every user sees the problem. Customers looking for cheaper products get wrong information, which may lower conversion and trust. It is not Critical because there is a workaround: customers can still find, add and buy every product, and no data or money is wrong. It is a regression in 4.2.0, so it should block the release or need explicit sign-off.

**Evidence attached**
- Screenshot of the sorted list with the two prices highlighted
- Short screen recording of steps 2–4
- Failed automated run: HTML report, failure screenshot and Playwright trace for TC07
- Browser console and network log (to show whether the API returns the wrong order or the UI sorts wrongly, e.g. sorting prices as text instead of numbers)
- Note that the same steps pass on release 4.1.x (if available) to confirm the regression

---

## B4. Message to the product manager (Thursday, release Friday)

> Hi <PM name>, quick update before tomorrow's release.
>
> We found two things. First, sorting products by "lowest price" shows them in the wrong order. Customers see a $29.99 item before a $15.99 one. It happens every time and was introduced in this release. Second, one checkout test fails about 1 time in 10, then passes when re-run. We don't yet know if real customers would hit it.
>
> **My recommendation:** fix the sorting bug before we release. It's visible to every shopper.
>
> **Practical alternative:** if Friday can't move, release with the "price" sort options hidden or with a known-issue note, and ship the fix early next week. Meanwhile I'll spend today finding out whether the checkout failure is a test problem or a real issue, and update you by <time> so you can decide with full information.
>
> Happy to jump on a quick call.

*(Word count: about 140)*

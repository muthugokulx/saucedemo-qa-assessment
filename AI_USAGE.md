# AI Usage Log

I used an AI assistant (Claude) for this assessment. Every place it was used is listed below.

| # | Where | What I asked the AI for | What was checked or changed |
|---|-------|-------------------------|-----------------------------|
| 1 | `MANUAL_TEST_SUITE.md` | Draft of the PO questions, 25 test cases, exploratory charter and strategy | Checked against the assessment brief: all required types are present (positive, negative, boundary, usability, browser/screen, accessibility, security). The strategy is 130 words (limit 150). Expected messages were matched to the error texts Sauce Demo shows. |
| 2 | `pages/`, `tests/`, `config/` | Page Object Model framework and automated tests mapped to the manual IDs | All 16 tests collect and pass (see below). All six required scenarios are covered. The password was moved out of the code into an environment variable / CI secret. Locators use stable ids and classes, not text. |
| 3 | `README.md` | Setup, run steps, mapping table, scaling paragraph | Mapping table cross-checked against the test names and manual IDs. |
| 4 | `ANSWERS.md` B1 | Review of the flawed test and a rewrite | Each problem was checked against the original snippet. The rewrite fixes every listed problem. |
| 5 | `ANSWERS.md` B2–B4 | Drafts of the evaluation checks, defect report and PM message | B4 word count checked (143, limit 150). |

## Verification status

- **First CI run failed by design:** all 16 tests stopped in setup with `SAUCE_PASSWORD is not set`, because the CI secret had not been added yet. This confirmed the config check works and no password is hardcoded. After adding the `SAUCE_PASSWORD` repository secret, the re-run passed.
- **GitHub Actions (`ui-tests` workflow, Chromium, run in parallel): all 16 tests passed** against https://www.saucedemo.com. The HTML and JUnit reports are uploaded as the `reports` artifact on each run.
- Section C is my own experience. The AI only helped me arrange my notes for the live discussion.

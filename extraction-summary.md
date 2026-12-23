# Extraction summary: Week 7, Embedded AI endpoints as a clinical product architecture

Extraction date: 25 November 2026. Source: GitHub REST API through `~/workspace/bin/gh-api-throttled`, calls run one at a time. Every number in the manuscript traces to the files listed here.

## Author record (full)

Query `author:rtmalikian type:pr`, three pages of 100, 100, 56 items (`search_all_p1.json`, `search_all_p2.json`, `search_all_p3.json`; count check `search_all_count.json`).

- Total pull requests: 256
- Merged: 84
- Closed unmerged: 68
- Open: 104
- Distinct repositories: 105
- Merged share of all requests: 32.8% (84 of 256). Merged among closed requests: 55.3% (84 of 152).

For comparison, the Week 6 extraction (18 November 2026) found 248 pull requests across 104 repositories, 78 merged, 64 closed unmerged, 106 open. The record grew by 8 requests and 1 repository in the week between extractions. Source: evidence/week6_extraction_summary.md; dataset evidence/week6_pr_dataset.csv version 2, 18 November 2026, SHA-256 9c491fb482c4830997d50c7d457a24d8162d6fa614ff1f225b3c61eb58951bc8.

## The eight products (the study's empirical base)

Eight open-source clinical AI products shipped 19 to 30 October 2026 under `rtmalikian`, one per week of the weekly clinical AI product launches series (Week 7 shipped two voice products on the same day). Repo metadata verified live today (`repo_<slug>.json`); issues verified live today (`issues_<slug>.json`, state=all); README text verified live today (`readme_<slug>.json` plus decoded `readme_<slug>.md`).

| Product | Shipped | Modality | Stars | Forks | Open issues | Last push |
|---|---|---|---|---|---|---|
| discharge-decoded | 2026-10-19 | Text | 0 | 0 | 6 | 2026-10-30 |
| prior-auth-copilot | 2026-10-21 | Text | 1 | 0 | 8 | 2026-10-30 |
| wound-delta | 2026-10-23 | Vision | 0 | 0 | 5 | 2026-10-31 |
| pill-tray | 2026-10-23 | Vision | 0 | 0 | 5 | 2026-10-31 |
| pose-not-pixels | 2026-10-24 | Video | 0 | 0 | 5 | 2026-10-28 |
| faceflag | 2026-10-24 | Vision | 0 | 0 | 5 | 2026-10-28 |
| callback-checklist | 2026-10-30 | Voice | 0 | 0 | 5 | 2026-10-30 |
| myvoice-lexicon | 2026-10-30 | Voice | 0 | 0 | 5 | 2026-10-30 |
| Total | 12 days | 4 modalities | 1 | 0 | 44 | |

All 8 repositories are Python. 42 of the 44 open issues are roadmap items under the manuscript's Section 2.2 rule (Roadmap title, or a body stating a future work item filed at the product's launch); all 44 are the author's own, all open, none from an outside user. Only 7 of the 44 issue titles begin with "Roadmap" (1 for discharge-decoded, 6 for prior-auth-copilot); a further 35 qualify under the body half of the rule as future-work items filed at launch. The remaining 2, prior-auth-copilot #6 and #7 (filed 28 October 2026, after the original launch), each name themselves a roadmap issue opened at the v0.2 launch in their bodies, but neither was filed at the product's original launch, so neither meets the rule as stated; they are counted as post-launch non-roadmap items. No pull request, fork, or external comment exists on any of the 8 repositories at extraction. The single star in the series sits on prior-auth-copilot.

Two repositories kept moving after their ship date. discharge-decoded gained a sixth issue (#6, snapshotting Epic specification provenance) and a last push on 30 October. prior-auth-copilot gained issues #6 to #8 (database read path, Postgres/k8s/Terraform live test, Epic specification provenance) and reached v0.2 with 104 tests. wound-delta and pill-tray were pushed on 31 October for the evidence corrections Raphael approved that day.

## Gateway endpoints (from the live READMEs)

Every product ships an embedded OpenAI-compatible gateway. Endpoint presence, counted from each live README:

- `/v1/chat/completions`: 8 of 8
- `/v1/embeddings`: 8 of 8
- `/v1/models`: 8 of 8
- `/v1/audio/speech`: 2 of 8 (callback-checklist, myvoice-lexicon)
- `/v1/audio/transcriptions`: 1 of 8 (myvoice-lexicon, stub path only)

## Tests and eval harness (source labelled per product)

Test counts stated in the live README are today's figures. Two products do not state a test count in the live README; their figures come from the workspace build record dated at ship and are labelled as such. Both were re-verified for this paper by counting test functions in the local build trees (`~/workspace/work/discharge-decoded/tests/`, `~/workspace/work/myvoice-lexicon/tests/`): discharge-decoded has 34 test functions, one parametrised over 2 fixtures, giving 35 pytest items; myvoice-lexicon has 38 test functions, two parametrised over 2 tiers each, giving 40 pytest items. The ship-record figures are the pytest item counts.

| Product | Tests | Source of test count | Eval result stated in the live README |
|---|---|---|---|
| discharge-decoded | 35 | Ship record, 2026-10-19 (live README states thresholds only: extraction precision/recall at least 0.80, red-flag recall at least 0.70, Flesch-Kincaid at most grade 6.0) | Ship record: extraction precision/recall 1.0, red-flag recall 1.0, Flesch-Kincaid at most 4.4 |
| prior-auth-copilot | 104 | Live README (v0.2; v0.1 at ship was 51) | Precision 1.0, recall 1.0, unsupported-claim rate 0 |
| wound-delta | 43 | Live README | Area-change MAE 0.07 points (max 0.12), red-flag recall 1.0 (10 of 10), frugal median 260 tokens per pair |
| pill-tray | 30 | Live README | Mismatch recall 1.0 (11 of 11), zero-VLM share 71.4% (10 of 14) |
| pose-not-pixels | 54 | Live README | TUG 0.00 s error on the synthetic 10.4 s case; knee ROM error 0.09 degrees, hip ROM 0.02 degrees; zero video payloads asserted in CI |
| faceflag | 44 | Live README | Brow ratio error within 0.02, smile ratio error within 0.02 |
| callback-checklist | 44 | Live README | Red-flag recall 1.000 (18 of 18), answer-slot accuracy 1.000 (52 of 52) |
| myvoice-lexicon | 40 | Ship record, 2026-10-30 (live README states no count) | 19 of 20 in-lexicon phrases selected (95%); 0 of 10 out-of-lexicon phrases forced into a wrong phrase |
| Total | 394 live; 341 at ship | | |

At-ship total 341 (35 + 51 + 43 + 30 + 54 + 44 + 44 + 40). Live total 394 (341 at ship plus 53 tests added by prior-auth-copilot v0.2 after ship). A breakdown by test type (unit, eval, infrastructure) is not stated in the deposited READMEs for most products.

Ship-record deposits (evidence/): pytest collection listings `pytest_collect_discharge-decoded.txt` (35 items: 34 functions, one parametrised over 2 fixtures) and `pytest_collect_myvoice-lexicon.txt` (40 items: 38 functions, two parametrised over 2 tiers each); Discharge Decoded eval rerun `discharge-decoded_eval_rerun_2026-11-25.txt` with its test file and truth files; agent notes `agent_notes_2026-10-19_discharge-decoded-ship.md` and `agent_notes_2026-10-21_prior-auth-ship.md`. No dated 19 October 2026 CI log exists; the Discharge Decoded achieved values rest on the 19 October agent note plus the 25 November 2026 rerun.

All eval numbers are synthetic-fixture only (Tier 4 in the series' evidence tiers). No product has real-patient, real-photo, or real-audio validation. That limit is stated in every README and in the manuscript.

## What this dataset does not contain

- No commit counts: the paper reports ship dates, push dates, stars, forks, and issues, all of which the API returns directly. Commit history was not extracted.
- No traffic or clone data: GitHub does not expose it through this API.
- No test counts for discharge-decoded and myvoice-lexicon from today's live record: the ship-record figures are used and labelled, not presented as live README figures.
- No launch-posting status: whether Raphael posted the X and LinkedIn launch drafts for these products is unknown and is not claimed anywhere.

## Files deposited with this paper

- `search_all_count.json`, `search_all_p1.json`, `search_all_p2.json`, `search_all_p3.json` (author record, 256 requests)
- `repo_<slug>.json` and `repo_<slug>.err` for all 8 products
- `issues_<slug>.json` and `issues_<slug>.err` for all 8 products
- `readme_<slug>.json`, `readme_<slug>.err`, and decoded `readme_<slug>.md` for all 8 products
- `week7_product_dataset.csv` (flat dataset, version 2, 25 November 2026, SHA-256 d6cbebe78f84deb066eeaaffb5c6fc0e2f31712562b3eb7235545d971437d9d7) and `week7_product_dataset_README.md` (companion dataset README carrying the version stamp, date, and checksum)
- `search_all_count.json` holds the search total count of 256 plus one full pull-request item, because the count-check call returns a search response with its first item attached; it is a count check that carries one item, not a bare count
- `make_figures.py` (builds Figures 1 to 3 from the CSV and the snapshots)
- `extraction-summary.md` (this file)

All `.err` files are 0 bytes except `evidence_dd.err`, which is 138 bytes and records the expected 404 for the Discharge Decoded EVIDENCE.md check. No call failed other than that expected 404.

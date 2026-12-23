# week7_product_dataset.csv, version 2

Dataset version 2, 25 November 2026 (revised for Gate 4, Loop 1).

SHA-256: d6cbebe78f84deb066eeaaffb5c6fc0e2f31712562b3eb7235545d971437d9d7

Companion file to the Week 7 manuscript "Eight clinical AI products on one
embedded gateway: a descriptive build record from a twelve-day open-source
series". Version 1 (25 November 2026) carried only the live test counts and
no endpoint or tier columns. Version 2 adds the per-product endpoint and
tier columns from evidence/endpoint_tier_matrix.csv, a shipped_input column
stating what input each product actually accepts, and a tests_at_ship column
so the at-ship total (341) and the live total (394) can both be recomputed
from this file.

## Columns

- repo: repository slug under rtmalikian.
- product: display name used in the manuscript prose.
- modality: modality by intended function (text, vision, video, voice).
- shipped_input: input the shipped product actually accepts. This is the
  corrected description: Pose-Not-Pixels and FaceFlag accept landmark JSON
  only; Callback Checklist takes no audio or transcript input; MyVoice
  Lexicon takes typed text through a simulated recogniser.
- shipped: ship date, first public push date in Pacific Time.
- repo_created, last_push: dates from the GitHub repository API at
  extraction, 25 November 2026. repo_created is the API date; it can fall
  on the next UTC day after a Pacific Time ship date.
- stars, forks, open_issues, issues_listed: live at extraction, 25 November
  2026.
- tests: test count as stated in the live README at extraction, except
  Discharge Decoded (35) and MyVoice Lexicon (40), which come from the
  dated build record at ship. Prior-Auth Co-Pilot is 104 in the live README
  (v0.2 at extraction); it shipped v0.1 with 51 tests.
- tests_at_ship: test count at ship. Sums to 341.
- test_count_source: live README, live README v0.2, or ship record with date.
- eval_headline: headline eval result as stated in the live README or ship
  record. All eval results are synthetic-fixture only.
- chat_completions, embeddings, models, audio_speech,
  audio_transcriptions: yes or no per product, counted from each live
  README (evidence/endpoint_tier_matrix.csv).
- dual_tier: yes for the six products from Week 3 onward; no for the first
  two products, which use stub, local, and upstream backends without tiers.
- local_backend, stub_backend, upstream_backend: yes or no per product.
  local_backend is no for Callback Checklist only. For MyVoice Lexicon the
  local backend covers the chat and embedding slots only; its audio
  endpoints are stub-only in v0.1.0.
- language, html_url: programming language and public repository URL.

## Totals that recompute from this file

- Tests at ship: 341 (35 + 51 + 43 + 30 + 54 + 44 + 44 + 40).
- Tests live at extraction: 394 (341 at ship plus 53 tests added by
  Prior-Auth Co-Pilot v0.2 after ship).
- Open issues: 44. Stars: 1. Forks: 0.

## Sources

GitHub REST API extraction, 25 November 2026 (raw JSON snapshots beside the
manuscript). Endpoint and tier columns: evidence/endpoint_tier_matrix.csv,
built from the eight decoded live READMEs. Ship-record counts:
evidence/pytest_collect_discharge-decoded.txt and
evidence/pytest_collect_myvoice-lexicon.txt; Prior-Auth Co-Pilot v0.1 count
of 51: evidence/agent_notes_2026-10-21_prior-auth-ship.md.

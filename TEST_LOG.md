# TEST_LOG.md

## 1. Baseline — matched, same task, same input, same scoring

Task: NVDA 1-ticker diligence brief.
Baseline, Dec 1, 2026, by hand + plain ChatGPT-4o, no product: 1 hour+, manual SEC EDGAR + Yahoo Finance + earnings PDFs, no citations, no debate, no brief, P/E hallucinated, ROIC and Altman Z missed.
Product, Dec 1, 2026, 5:16 PM, same NVDA task: Stage 1 ~15 seconds, Price $156.67, P/E 16.83x, EV/EBITDA 14.87x, ROIC 76.26%, Altman Z 5.44 Safe, FCF $99.24B, source + date on every KPI, debate BUY 82, Bull 4 / Bear 1, 1-page brief with citations [1]-[5].
Scoring, same for both: time, KPIs with source, citations, debate yes/no, brief yes/no, errors.

| Run | Date | Input | Actual | Time | KPIs w/ Source | Citations | Debate | Brief | Errors | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline, manual + ChatGPT-4o | Dec 1 | NVDA | 1+ hour by hand, P/E hallucinated, ROIC and Altman Z missed | 1 hour+ | 0 | 0 | No | No | Hallucinated P/E | Fail |
| Baseline, plain single-prompt LLM, no scaffolding | Dec 7 | NVDA | Direct mistral-large prompt timed out at 60.0s, APITimeoutError | 60.0s timeout | 0 | 0 | No | No | Timeout | Fail |
| Product, live UI, Dec 1 | Dec 1, 5:16 PM | NVDA | Price $156.67, P/E 16.83x, EV/EBITDA 14.87x, ROIC 76.26%, Altman Z 5.44 Safe, FCF $99.24B, BUY 82, Bull 4 / Bear 1 | ~15s Stage 1 | 6 | 5 | Yes | Yes | 0 | Pass |
| Product, CLI re-run, Dec 7 | Dec 7 | NVDA | Live data Dec 7, P/E 14.1x, EV/EBITDA 13.51x, ROIC 76.26%, Altman Z 5.44 Safe, FCF $99.24B, BUY 81% | 3.94s | 6 | 5 | Yes | Yes | 0 | Pass |
| Product, UI re-run, Dec 7 | Dec 7 | NVDA | Stage 1 6.24s, Stage 2 6.28s, Stage 3+4 32.75s, BUY 81%, brief .pdf/.docx/.md | 32.75s Stage 3+4 | 6 | 5 | Yes | Yes | 0 console errors | Pass |

> **Note on Dec 7 CLI P/E `14.1x`:** Dec 7 CLI re-run P/E `14.1x` was a separate Dec 7 live Yahoo run, not a correction of Dec 1. It is now superseded by the Dec 7, 6:45 PM ET fixed live test on Vercel (commit `3cb2a9f`, after the P/E fix): `NVDA` Price `$130.87`, P/E `16.54x` (`$130.87 / $7.91` SEC XBRL 4Q TTM), EV/EBITDA `15.75x`, ROIC `76.26%`, Altman Z `4.4 Safe`, FCF `$134.09B`, Market Cap `$3160.12B`, `BUY 81%`, Target `$170.13`, Stage 1 `15.99s`, `Proceed True`, `0` console errors; and `ALGN` Price `$156.18`, P/E `22.77x` (`$156.18 / $6.86` SEC XBRL 4Q TTM, web `22.77x` exact), EV/EBITDA `11.49x`, ROIC `13.37%`, Altman Z `4.02 Safe`, FCF `$0.60B`, Market Cap `$11.01B`, `BUY 81%`, Target `$203.03`, Stage 1 `6.81s`, `Proceed True`, `0` console errors. Do not present P/E `14.1x` as the current live number; Dec 1 canonical remains Price `$156.67`, P/E `16.83x`, `BUY 82`.

Note: Dec 1 and Dec 7 P/E and EV/EBITDA differ because they are live Yahoo Finance data on different days. Dec 1 is the canonical demo run. Dec 7 is a separate re-run, not a correction of Dec 1. Old log numbers P/E 16.69x, EV/EBITDA 16.11x, ROIC 12.50%, Altman Z 3.10 are superseded.

## 2. Checks — 5 structured checks, 1 adversarial

1. Stage 1 SEC audit, NVDA, Dec 1, 5:16 PM. Expected: live P/E, EV/EBITDA, ROIC, Altman Z, FCF with source. Actual: P/E 16.83x, EV/EBITDA 14.87x, ROIC 76.26%, Altman Z 5.44 Safe, FCF $99.24B, SEC EDGAR / Yahoo Finance, fetched Dec 1, 5:16 PM. Pass.
2. Huang lead, live SEC EDGAR 8-K Item 5.02, sorted filing date descending. Expected: latest filing, Nov 23 reinstatement, not Nov 12 resignation. Actual: Reinstated Nov 22, filed Nov 23, 2026, Acc. 0001045810-26-000090, Kress stays CFO. Pass.
   - Stage 2 — Primary Diligence Call: Runs a Vapi expert call with transcript. The user picks the expert, the call is optional, Skip Call is allowed. Dec 1 demo: Skip Call, no live Vapi call on Dec 1, transcript from a prior call was used.
3. Debate, NVDA. Expected: Bull vs Bear, not consensus, with conviction. Actual: BUY, conviction 82, Bull 4 / Bear 1. 82% is debate council confidence, not an 82% chance of making money. Pass.
4. Brief, NVDA. Expected: 1-page brief with citations [1]-[5], one-line thesis, bear case first. Actual: brief generated with citations [1]-[5]. Thesis and bear-first were added Dec 7, commit 69f7794, per Tester 2 feedback. Pass.
5. Adversarial, meant to break it: no Google Sheets auth, LangChain stringification to NIM causing loops / timeouts. Expected: clear error, no silent stall. Actual, Dec 1 morning: Stage 1 stalled ~5.5 min, 2 telemetry lines, no numbers, no error. Fail, then fixed, see Section 4. Retest Dec 1, 5:16 PM: Stage 1 ~15 seconds. Pass after fix.

## 3. Outside testers — uncoached, 3 testers

- **Tester 1 (Sat Dec 5, 2026, uncoached — Ticker: `FLY` Aerospace, live Vapi call on `FLY`, not `NVDA`):** L/S Analyst, Quant Finance Society — tested `FLY` Aerospace, with a live Vapi call on `FLY`, not on `NVDA`.
  - **Feedback:** *"Current voice sounds a bit AI. Use a more human voice."* / *"Add more KPIs, more in-depth financial info top-tier analysts use."* *(The voice feedback is about the `FLY` live call on Dec 5, not about the `NVDA` Dec 1 run.)*
  - **Next step (not yet built):** NVIDIA Magpie TTS Zeroshot, 5-second consented voice clip, and deeper KPI set PEG, FCF Yield, ROIC vs WACC, Cash Conversion Cycle, Debt/EBITDA, Interest Coverage, Revenue / EPS CAGR, share-count dilution.
  - **`FLY` public figures:** total backlog `$1.67B`, RPO `$549M`, book-to-bill `0.5x`, launch `$4.72M` vs spacecraft `$106.0M` Q3.
- **Tester 2 (Dec 6, uncoached — Ticker: `NVDA`):** Junior Analyst, IAG — tested `NVDA`, Dec 6.
  - **Feedback:** *"The debate is strong, but I want the bear case first, and a one-line thesis at the top of the brief so I can skim it in 10 seconds."*
  - **Change (done Dec 7):** One-line thesis added, bear case first in the brief.
- **Tester 3 (Dec 6, uncoached — Ticker: `AAPL`):** Friend, IU Kelley — tested `AAPL`, Dec 6.
  - **Feedback:** *"The KPI cards are clear, but I could not tell where the numbers came from. I want a source and date on every card, not just in the table below."*
  - **Change (done Dec 7):** Source + fetch date on every KPI card.

*(Nov 25–27 testers predate the current modular code, do not count as current testers.)*

## 4. Real failure caught and fixed

Dec 1 morning, Stage 1 stall: ~5.5 minutes, only 2 telemetry lines, no numbers, no error, no timeout. Proceed was reachable even though Stage 1 never completed. Fix: per-sub-step logging, 60-second timeout, clear error message. Retest Dec 1, 5:16-5:18 PM: Stage 1 ~15 seconds, telemetry moving, calculations at 17:16:42, earnings ~12 sec, Proceed gating worked.
Dec 7 restyle and verification: TopBar sticky, dark stepper, zero horizontal overflow at 1602x1080, 0 Next.js / console errors on localhost:4000, 15/15 unit tests passing, python3 -m unittest discover -s tests.

## 5. Commits

- **Week 1:** Nov 28–29 (satisfied).
- **Week 2:** Dec 3, Dec 5, Dec 7 (satisfied — banked on `main`), commits `9dedc53`, `0c86219`, `69f7794`, `52eead2`, `2a04105`, `1156f7e`, `750a01b`, `951b9ed`:
  - `71680f7`, Dec 7, 12:24 PM ET — feat add live UI/backend, reconcile reports, update docs and 3 testers
  - `28e355d`, Dec 7, 4:51 PM ET — `sec_auditor.py` Yahoo v8 chart + SEC EDGAR XBRL fallback
  - `b4e9478`, Dec 7, 5:00 PM ET — `reports/verified_cache.json` + `sec_auditor.py` cache fallback + UI cache label
  - `a1c78cb`, Dec 7, 5:05 PM ET — Demo Link added to `docs/index.md` and `README.md`
  - `3cb2a9f`, Dec 7, 6:35 PM ET — SEC EDGAR XBRL TTM `EarningsPerShareDiluted` + Yahoo v8 chart Price + `(0, 100]` P/E cache gate, `15/15` unit tests OK

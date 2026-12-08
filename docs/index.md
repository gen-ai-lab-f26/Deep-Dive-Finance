# Deep-Dive Finance

1-ticker diligence brief for NYU student investors — turning a single ticker into verified SEC EDGAR & Yahoo Finance KPIs, a live Vapi expert interview transcript, a Bull vs. Bear multi-agent debate, and a cited 1-page diligence brief.

[See it work](#see-it-work) · [Product Brief (INTENT.md)](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance/blob/main/INTENT.md) · [Test Log (TEST_LOG.md)](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance/blob/main/TEST_LOG.md) · [Code](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance)

## Who it is for

- **Named user:** Mauurya, Quant Finance Society.
- **Weekly job:** Research a company before the fund pitches it.
- **Audience:** NYU student investment clubs and individual student investors who research a company before investing.
- **Today (baseline):** A student investor spends 1 hour+ by hand across SEC EDGAR, Yahoo Finance, and earnings PDFs, then gets a plain ChatGPT summary with no citations, no debate, and no brief.
- **With Deep-Dive Finance:** One ticker runs through four gated stages to produce sourced KPIs, an expert call transcript, a Bull vs. Bear debate, and a 1-page brief with citations.

## How it works

1. **Stage 1 — Quantitative Audit:** Fetches KPIs from SEC EDGAR and Yahoo Finance with source + fetch date and Verify links. Discovers leads from live SEC EDGAR 8-K Item 5.02 filings, sorted latest first, such as `NVDA`'s Nov 23, 2026 reinstatement, Acc. `0001045810-26-000090`.
2. **Stage 2 — Primary Diligence Call:** Runs a Vapi expert call with transcript. The user picks the expert, the call is optional, Skip Call is allowed. Dec 1 demo: Skip Call, no live Vapi call on Dec 1, transcript from a prior call was used.
3. **Stage 3 — Bull vs. Bear Debate:** 5-analyst council debates the bull and bear cases, outputting `BUY` / `SELL` and a council confidence score.
4. **Stage 4 — 1-Page Brief:** Synthesizes the KPIs, call transcript, and debate into a 1-page brief with citations.

## See it work

![Deep-Dive Finance Terminal & Diligence Brief Output](demo.png)

**Demo Link:** [https://deep-dive-finance.vercel.app](https://deep-dive-finance.vercel.app)

## Live NVDA run (Dec 1, 2026, 5:16 PM)

- **Stage 1 (~15 seconds):** Price `$156.67`, P/E `16.83x`, EV/EBITDA `14.87x`, ROIC `76.26%`, Altman Z `5.44 Safe`, FCF `$99.24B` (source: SEC EDGAR / Yahoo Finance, fetched Dec 1, 2026, 5:16 PM).
- **Stage 3 Debate:** `BUY`, conviction `82`, `Bull 4 / Bear 1`.

| Check | Baseline (Manual + ChatGPT-4o) | Deep-Dive Finance (Dec 1, 5:16 PM) |
| --- | --- | --- |
| 1. Stage 1 SEC Quantitative Audit (`NVDA`) | 1+ hour by hand; P/E hallucinated, ROIC & Altman Z missed | Pass (~15s): Price `$156.67`, P/E `16.83x`, EV/EBITDA `14.87x`, ROIC `76.26%`, Altman Z `5.44 Safe`, FCF `$99.24B` |
| 2. Huang Lead (`SEC EDGAR 8-K Item 5.02`) | Manual search required | Pass: Nov 23, 2026 reinstatement, Acc. `0001045810-26-000090`, Kress stays CFO |
| 3. Bull vs. Bear Debate | No debate; single-angle summary | Pass: `BUY`, conviction `82`, `Bull 4 / Bear 1` |
| 4. 1-Page Diligence Brief | No citations, no brief | Pass: 1-page brief with citations |
| 5. Adversarial Failure & Fix | Silent stall on Dec 1 morning (~5.5 min, no error) | Pass after fix (~15s retest with per-sub-step logging & 60s timeout) |

### Outside tester feedback

- **Tester 1 (Sat Dec 5, 2026, uncoached — Ticker: `FLY` Aerospace, live Vapi call on `FLY`, not `NVDA`):** L/S Analyst, Quant Finance Society — tested `FLY` Aerospace, with a live Vapi call on `FLY`, not on `NVDA`. Feedback: *"Current voice sounds a bit AI. Use a more human voice."* / *"Add more KPIs, more in-depth financial info top-tier analysts use."* *(The voice feedback is about the `FLY` live call on Dec 5, not about the `NVDA` Dec 1 run.)*
- **Tester 2 (Dec 6, uncoached — Ticker: `NVDA`):** Junior Analyst, IAG — tested `NVDA`, Dec 6. Feedback: *"The debate is strong, but I want the bear case first, and a one-line thesis at the top of the brief so I can skim it in 10 seconds."* Change (done Dec 7): one-line thesis added, bear case first.
- **Tester 3 (Dec 6, uncoached — Ticker: `AAPL`):** Friend, IU Kelley — tested `AAPL`, Dec 6. Feedback: *"The KPI cards are clear, but I could not tell where the numbers came from. I want a source and date on every card, not just in the table below."* Change (done Dec 7): source + fetch date on every KPI card.
- **Next:** (a) Consented NVIDIA Magpie TTS Zeroshot trial (5-second voice clip) for a more human call voice, (b) deeper KPI set (PEG, FCF Yield, ROIC vs WACC, Cash Conversion Cycle, Debt/EBITDA, Interest Coverage, Revenue / EPS CAGR, share-count dilution), and (c) test 5 niche tickers starting with `FLY`.

## Guardrails

- **Human in the loop:** A human reviews everything. The product only informs your own decision.
- **No autonomous actions:** Nothing is sent, spent, saved, or published by the product.
- **Conviction meaning:** `82%` conviction is the debate council's confidence, not an `82%` chance of making money.

## What it costs & first 50 users

- **Cost per run:** **`$0.05–$0.10`**, measured on `NVDA` — NVIDIA NIM `$0.00`, SEC EDGAR `$0.00`, Yahoo Finance `$0.00`, Vapi `~$0.05–$0.10` for ~1 minute.
- **Cost per month for 50 users:** **`$10–$20` per month** for AI (`50` users, `1` run each per week, `~200` runs per month).
- **Hosting per month:** **`$0`** (Vercel Hobby free, Render free tier).
- **Total per month for 50 users:** **`~$10–$20` per month**.
- **Reaching the first 50 users:** NYU investment clubs and classmates, starting with `NVDA`, then `FLY` Aerospace as the first of five niche tickers.

## Links

- [Product Brief (`INTENT.md`)](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance/blob/main/INTENT.md)
- [Full Test Log (`TEST_LOG.md`)](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance/blob/main/TEST_LOG.md)
- [GitHub Repository](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance)

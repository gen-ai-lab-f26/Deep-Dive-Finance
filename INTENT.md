# INTENT.md: one-page product brief

**Product:** Deep-Dive Finance · **Team:** Mayank Hinduja · **Product Page:** https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/

## 1. Problem

A student investor researching a company before they buy spends 1 hour+ by hand across SEC EDGAR, Yahoo Finance, and earnings PDFs, then gets a plain ChatGPT summary with no citations, no debate, and no brief.

## 2. Who it is for

- **Named user:** Mauurya, Quant Finance Society (no last name).
- **Job (weekly):** Research a company before the fund pitches it.
- **Audience:** NYU student investment clubs and individual student investors who research a company before investing.

## 3. What it does

Deep-Dive Finance produces a 1-ticker diligence brief across four stages:
- **Stage 1 — Quantitative Audit:** Fetches KPIs from SEC EDGAR and Yahoo Finance with source + fetch date and Verify links. Discovers leads from live SEC EDGAR 8-K Item 5.02 filings, sorted latest first, such as `NVDA`'s Nov 23, 2026 reinstatement, Acc. `0001045810-26-000090`.
- **Stage 2 — Primary Diligence Call:** Runs a Vapi expert call with transcript. The user picks the expert, the call is optional, Skip Call is allowed. Dec 1 demo: Skip Call, no live Vapi call on Dec 1, transcript from a prior call was used.
- **Stage 3 — Bull vs. Bear Debate:** 5-analyst council debates the bull and bear cases, outputting `BUY` / `SELL` and a council confidence score.
- **Stage 4 — 1-Page Brief:** Synthesizes the KPIs, call transcript, and debate into a 1-page brief with citations.

## 4. Why someone would trust it

- Every KPI has a source + fetch date (SEC EDGAR / Yahoo Finance) with Verify links.
- The Huang lead is fetched live from SEC EDGAR 8-K Item 5.02, sorted by filing date (latest first): Nov 23, 2026 reinstatement, Acc. `0001045810-26-000090`.
- `82%` conviction is the debate council's confidence, not an 82% chance of making money.

## 5. Where a person stays in the loop

A human reviews everything. The product only informs your own decision. Nothing is sent, spent, saved, or published by it.

## 6. What one run costs

- **Cost per run:** `$0.05–$0.10`, measured on `NVDA`.
- **Breakdown:** NVIDIA NIM `$0.00`, SEC EDGAR `$0.00`, Yahoo Finance `$0.00`, Vapi `~$0.05–$0.10` for ~1 minute.
- **Cost per month for 50 users:** `$10–$20` per month for AI (`50` users, `1` run each per week, `~200` runs per month).
- **Hosting per month:** `$0` (Vercel Hobby free, Render free tier).
- **Total per month for 50 users:** `~$10–$20` per month.

## 7. How you will reach your first 50 users

NYU investment clubs and classmates, starting with `NVDA`, then `FLY` (FLY Aerospace) as the first of five niche tickers.

## 8. What you tested

- **Live retest (`NVDA`, Dec 1, 2026, 5:16 PM):** Stage 1 ~15 seconds — Price `$156.67`, P/E `16.83x`, EV/EBITDA `14.87x`, ROIC `76.26%`, Altman Z `5.44 Safe`, FCF `$99.24B`.
- **Real failure fixed:** Stage 1 stalled on Dec 1 morning (~5.5 min, no error). Fixed with per-sub-step logging, 60-second timeout, and clear error; retest completed in ~15 seconds.
- **Tester 1 (Sat Dec 5, 2026, uncoached — Ticker: `FLY` Aerospace, live Vapi call on `FLY`, not `NVDA`):** L/S Analyst, Quant Finance Society — tested `FLY` Aerospace, with a live Vapi call on `FLY`, not on `NVDA`. Feedback: *"Current voice sounds a bit AI. Use a more human voice."* / *"Add more KPIs, more in-depth financial info top-tier analysts use."* *(The voice feedback is about the `FLY` live call on Dec 5, not about the `NVDA` Dec 1 run.)* Next step (not yet built): NVIDIA Magpie TTS Zeroshot, 5-second consented voice clip, and deeper KPI set (PEG, FCF Yield, ROIC vs WACC, Cash Conversion Cycle, Debt/EBITDA, Interest Coverage, Revenue / EPS CAGR, share-count dilution).
- **Tester 2 (Dec 6, uncoached — Ticker: `NVDA`):** Junior Analyst, IAG — tested `NVDA`, Dec 6. Feedback: *"The debate is strong, but I want the bear case first, and a one-line thesis at the top of the brief so I can skim it in 10 seconds."* Change (done Dec 7): one-line thesis added, bear case first in the brief.
- **Tester 3 (Dec 6, uncoached — Ticker: `AAPL`):** Friend, IU Kelley — tested `AAPL`, Dec 6. Feedback: *"The KPI cards are clear, but I could not tell where the numbers came from. I want a source and date on every card, not just in the table below."* Change (done Dec 7): source + fetch date on every KPI card.

## 9. What you will do next

- **(a)** Consented NVIDIA Magpie TTS Zeroshot trial (5-second voice clip) to make the call voice more human.
- **(b)** Deeper KPI set: PEG, FCF Yield, ROIC vs WACC, Cash Conversion Cycle, Debt/EBITDA, Interest Coverage, Revenue / EPS CAGR, and share-count dilution.
- **(c)** Test 5 niche tickers, starting with `FLY`.

# INTENT.md: one-page product brief

Keep it to one page. Write it first, then update it when testing changes your mind.

**Product:** Deep-Dive Finance · **Team:** Mayank Hinduja · **Product Page:** https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/

## 1. Problem

A student investor researching a company before they buy spends 30+ minutes by hand across SEC EDGAR, Yahoo Finance, and earnings PDFs, then gets a plain ChatGPT summary with no citations, no debate, and no brief.

## 2. Who it is for

- **Named user:** Mauurya, Quant Finance Society (no last name).
- **Job (weekly):** Research a company before the fund pitches it.
- **Audience:** NYU student investment clubs and individual student investors who research a company before investing.

## 3. What it does

Deep-Dive Finance produces a 1-ticker diligence brief across four stages:
- **Stage 1:** SEC EDGAR + Yahoo Finance KPIs, with source + date.
- **Stage 2:** Vapi call with an expert, with transcript.
- **Stage 3:** Bull-versus-bear debate, yielding `BUY` / `SELL` and conviction.
- **Stage 4:** 1-page brief with citations.

## 4. Why someone would trust it

- Every KPI has a source + fetch date (SEC EDGAR / Yahoo Finance) with Verify links.
- The Huang lead is fetched live from SEC EDGAR 8-K Item 5.02, sorted by filing date (latest first): Nov 23, 2026 reinstatement, Acc. `0001045810-26-000090`.
- `82%` conviction is the debate council's confidence, not an 82% chance of making money.

## 5. Where a person stays in the loop

A human reviews everything. The product only informs your own decision. Nothing is sent, spent, saved, or published by it.

## 6. What one run costs

- **Cost per run:** `$0.05–$0.10` per run.
- **Breakdown:** NVIDIA NIM `$0.00`, SEC EDGAR `$0.00`, Yahoo Finance `$0.00`, Vapi `~$0.05–$0.10` for ~1 minute.

## 7. How you will reach your first 50 users

NYU investment clubs and classmates, starting with `NVDA`, then `FLY` (FLY Aerospace) as the first of five niche tickers.

## 8. What you tested

- **Live retest (`NVDA`, Dec 1, 2026, 5:16 PM):** Stage 1 ~15 seconds — Price `$156.67`, P/E `16.83x`, EV/EBITDA `14.87x`, ROIC `76.26%`, Altman Z `5.44 Safe`, FCF `$99.24B`.
- **Real failure fixed:** Stage 1 stalled on Dec 1 morning (~5.5 min, no error). Fixed with per-sub-step logging, 60-second timeout, and clear error; retest completed in ~15 seconds.
- **Outside tester 1 (Sat Dec 5):** L/S Analyst, Quant Finance Society — tested `FLY` Aerospace; feedback: voice sounds AI and wants more KPIs.
- **Outside testers:** Sat Dec 5, L/S Analyst, Quant Finance Society (tested `FLY` Aerospace; feedback: voice sounds AI and wants more KPIs); Junior Analyst, IAG (tested `NVDA`, Dec 6); and Friend, IU Kelley (tested `AAPL`, Dec 6).

## 9. What you will do next

- **(a)** Consented NVIDIA Magpie TTS Zeroshot trial (5-second voice clip) to make the call voice more human.
- **(b)** Deeper KPI set: PEG, FCF Yield, ROIC vs WACC, Cash Conversion Cycle, Debt/EBITDA, Interest Coverage, Revenue / EPS CAGR, and share-count dilution.
- **(c)** Test 5 niche tickers, starting with `FLY`.

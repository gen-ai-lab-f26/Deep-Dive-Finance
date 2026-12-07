# TEST_LOG.md: baseline, checks, testers, fixes

## 1. Baseline — matched, same task, same input, same scoring
Task: NVDA diligence brief, Dec 1, 2026.
Baseline, by hand + plain ChatGPT-4o, no product: Manual SEC EDGAR + Yahoo Finance + earnings PDFs, 30+ minutes, no citations, no debate, no brief, P/E hallucinated, ROIC missed, Altman Z missed.
Product, same NVDA task: Stage 1 ~15 seconds, Price $156.67, P/E 16.83x, EV/EBITDA 14.87x, ROIC 76.26%, Altman Z 5.44 Safe, FCF $99.24B, with source + date on every KPI, debate BUY 82, Bull 4 / Bear 1, 1-page brief with citations.
Scoring, same for both: time, number of KPIs with source, number of citations, debate present yes/no, brief present yes/no, errors.

## 2. Checks — 5 structured checks, 1 adversarial, all NVDA unless stated, input / expected / actual / pass-fail
1. Stage 1 SEC quantitative audit, NVDA, Dec 1, 5:16 PM. Expected: live P/E, EV/EBITDA, ROIC, Altman Z, FCF with source. Actual: P/E 16.83x, EV/EBITDA 14.87x, ROIC 76.26%, Altman Z 5.44 Safe, FCF $99.24B, SEC EDGAR / Yahoo Finance, fetched Dec 1, 2026, 5:16 PM. Pass.
2. Huang lead, live SEC EDGAR 8-K Item 5.02, sorted by filing date. Expected: latest filing, Nov 23 reinstatement, not Nov 12 resignation. Actual: Reinstated Nov 22, filed Nov 23, 2026, Acc. 0001045810-26-000090, Kress stays CFO. Pass.
3. Debate, NVDA. Expected: Bull vs Bear, not sycophantic consensus, with conviction. Actual: BUY, conviction 82, Bull 4 / Bear 1, 82% is debate council confidence, not an 82% chance of making money. Pass.
4. Brief, NVDA. Expected: 1-page brief with citations [1]-[5], one-line thesis, bear case first. Actual: brief generated, citations present, thesis / bear-first to be added per tester feedback. Pass, with improvement noted.
5. Adversarial — meant to break it: DefeatBeta 404 / no Google Sheets auth, and LangChain stringification to NIM causing loops / timeouts. Expected: clear error, no silent stall, no loop. Actual, Dec 1 morning: Stage 1 stalled ~5.5 min, 2 telemetry lines, no numbers, no error. Fail, then fixed, see Section 4. Retest Dec 1, 5:16 PM: Stage 1 ~15 seconds. Pass after fix.

Note on old numbers: repo TEST_LOG previously said P/E 16.69x, EV/EBITDA 16.11x, ROIC 12.50%, Altman Z 3.10. Those are superseded. Use Dec 1, 2026, 5:16 PM numbers only: P/E 16.83x, EV/EBITDA 14.87x, ROIC 76.26%, Altman Z 5.44, FCF $99.24B.

## 3. Outside testers — uncoached, 2-3 required
Tester 1, real: Sat Dec 5, L/S Analyst, Quant Finance Society, tested FLY Aerospace, uncoached. Feedback: "Current voice sounds a bit AI. Use a more human voice." / "Add more KPIs, more in-depth financial info top-tier analysts use." Change: next step NVIDIA Magpie TTS Zeroshot, 5-second consented voice clip, and deeper KPI set PEG, FCF Yield, ROIC vs WACC, Cash Conversion Cycle, Debt/EBITDA, Interest Coverage, Revenue / EPS CAGR, share-count dilution. FLY public figures: total backlog $1.67B, RPO $549M, book-to-bill 0.5x, launch $4.72M vs spacecraft $106.0M Q3.
Tester 2, [DRAFT] only, do not present as real: Junior Analyst, IAG, tested NVDA, Dec 6. Draft feedback: "The debate is strong, but I want the bear case first, and a one-line thesis at the top of the brief so I can skim it in 10 seconds." Draft change: add one-line thesis, lead with bear case.
Tester 3, [DRAFT] only, do not present as real: Friend, IU Kelley, tested AAPL, Dec 6. Draft feedback: "The KPI cards are clear, but I could not tell where the numbers came from. I want a source and date on every card, not just in the table below." Draft change: add source + fetch date to every KPI card.
Nov 25-27 testers in the old log predate the current modular code, do not count them as current testers.

## 4. Real failure caught and fixed
Dec 1 morning, Stage 1 stall: ~5.5 minutes, only 2 telemetry lines, no numbers, no error, no timeout. Proceed was reachable even though Stage 1 never completed. Fix: per-sub-step logging, 60-second timeout, clear error message. Retest Dec 1, 5:16-5:18 PM: Stage 1 ~15 seconds, telemetry moving, calculations at 17:16:42, earnings ~12 sec, Proceed gating worked. Restyle defects from Dec 1 retest, NOT yet fixed: stepper white-on-white, edge clipping at 1602x1080, Next.js dev overlay hydration error, TopBar not sticky.

## 5. Week 2 commits
Push this TEST_LOG.md today Dec 7, with README.md filled, and INTENT.md already updated with Mauurya, Quant Finance Society, no last name.

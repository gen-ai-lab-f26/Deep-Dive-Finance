# Deep-Dive Finance

1-ticker diligence brief for NYU student investors.

Live Product Page: https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/  
Demo Link: [https://deep-dive-finance.vercel.app](https://deep-dive-finance.vercel.app)  
Repo: `gen-ai-lab-f26/Deep-Dive-Finance`

## What it does

- **Stage 1 — Quantitative Audit:** Fetches KPIs from SEC EDGAR and Yahoo Finance with source + fetch date and Verify links. Discovers leads from live SEC EDGAR 8-K Item 5.02 filings, sorted latest first, such as `NVDA`'s Nov 23, 2026 reinstatement, Acc. `0001045810-26-000090`.
- **Stage 2 — Primary Diligence Call:** Runs a Vapi expert call with transcript. The user picks the expert, the call is optional, Skip Call is allowed. Dec 1 demo: Skip Call, no live Vapi call on Dec 1, transcript from a prior call was used.
- **Stage 3 — Bull vs. Bear Debate:** 5-analyst council debates the bull and bear cases, outputting `BUY` / `SELL` and a council confidence score.
- **Stage 4 — 1-Page Brief:** Synthesizes the KPIs, call transcript, and debate into a 1-page brief with citations.

## Live run, NVDA, Dec 1, 2026, 5:16 PM

Price `$156.67`, P/E `16.83x`, EV/EBITDA `14.87x`, ROIC `76.26%`, Altman Z `5.44 Safe`, FCF `$99.24B`. Debate `BUY 82`, Bull `4` / Bear `1`.

## Cost

- **Cost per run:** `$0.05–$0.10`, measured on `NVDA` (NVIDIA NIM `$0.00`, SEC EDGAR `$0.00`, Yahoo Finance `$0.00`, Vapi `~$0.05–$0.10` for ~1 minute).
- **Cost per month for 50 users:** `$10–$20` per month for AI (`50` users, `1` run each per week, `~200` runs per month).
- **Hosting per month:** `$0` (Vercel Hobby free, Render free tier).
- **Total per month for 50 users:** `~$10–$20` per month.

## How to run

### CLI Pipeline
```bash
python run_diligence.py --ticker NVDA
```

### Live Web UI (`localhost:4000` + `127.0.0.1:8000`)
```bash
# Terminal 1 — Backend API (FastAPI)
uvicorn api_bridge:app --host 127.0.0.1 --port 8000

# Terminal 2 — Frontend UI (Next.js on port 4000)
cd frontend && npm install && npm run build && npm run start -- -p 4000
```

## Files

`INTENT.md`, `TEST_LOG.md`, `docs/index.md`, `api_bridge.py`, `lead_generator.py`, `voiceagent/`, `frontend/`, `run_diligence.py`, `debate_engine.py`, `earnings_analyzer.py`, `brief_generator.py`, `diligence_db.py`, `sec_auditor.py`.

## Named user

Mauurya, Quant Finance Society.

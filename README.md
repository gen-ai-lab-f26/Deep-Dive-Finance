# Deep-Dive Finance

1-ticker diligence brief for NYU student investors.

Live Product Page: https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/  
Demo Link: [https://deep-dive-finance.vercel.app](https://deep-dive-finance.vercel.app)  
Repo: `gen-ai-lab-f26/Deep-Dive-Finance`

## What it does

- **Stage 1:** KPIs from SEC EDGAR + Yahoo Finance, with source + date.
- **Stage 2:** Vapi expert call, transcript.
- **Stage 3:** Bull vs Bear debate, BUY / SELL, conviction.
- **Stage 4:** 1-page brief with citations.

## Live run, NVDA, Dec 1, 2026, 5:16 PM

Price `$156.67`, P/E `16.83x`, EV/EBITDA `14.87x`, ROIC `76.26%`, Altman Z `5.44 Safe`, FCF `$99.24B`. Debate `BUY 82`, Bull `4` / Bear `1`.

## Cost

`$0.05–$0.10` per run.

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

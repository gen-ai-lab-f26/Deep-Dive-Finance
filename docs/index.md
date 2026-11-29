# Deep-Dive Finance

Autonomous equity research and adversarial diligence desk for NYU student investors — turning a single ticker into verified SEC financials, 4-quarter earnings call intelligence, and an evidence-backed Bull vs. Bear debate brief in minutes.

[See it work](#see-it-work) · [Try it](https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/) · [Code](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance)

## Who it's for

**The person:** NYU student investment clubs (such as the Stern Quantitative Finance Society and student investment funds) and individual student investors preparing equity research pitches.

**Today:** Student analysts spend 10–15 hours reading 100+ page 10-K/10-Q filings, scrubbing 4 quarters of earnings call transcripts, and compiling pitch decks by hand. When they paste a ticker into a plain AI chat, they receive a single-angle, sycophantic summary with unverified numbers, outdated metrics, and zero adversarial pressure testing.

**With Deep-Dive Finance:** In one sitting (under 3 minutes), an investor enters a ticker (e.g., `NVDA`) and receives an audited financial solvency breakdown, synthesized 4-quarter earnings call guidance, primary diligence expert lead generation with automated Vapi AI voice interviews, and a multi-agent Bull vs. Bear debate that produces a publication-ready 1-Page Diligence Brief (`.docx` and `.md`).

## See it work

![Deep-Dive Finance Terminal & Diligence Brief Output](demo.png)

[Watch our 90-second demo video](https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/) (Full interactive screencast & pipeline walkthrough)

## How it works

1. **Ticker Ingestion & Financial Audit:** The user enters a single ticker. The system queries SEC EDGAR and Yahoo Finance to extract verified balance sheets, income statements, and cash flows, calculating P/E, EV/EBITDA, ROIC, Free Cash Flow, and Altman Z solvency score.
2. **Earnings Intelligence:** The engine scrapes the last 4 quarters of earnings call transcripts, using NVIDIA NIM Mistral Large to isolate revenue drivers, margin headwinds, tone trajectory, and quarter-over-quarter guidance changes.
3. **Primary Diligence Lead Gen & Voice Telephony:** Identifies relevant industry and supply chain experts, generates tailored interview questionnaires, and optionally initiates automated phone calls via Vapi AI to capture primary ground-truth insights.
4. **Multi-Agent Adversarial Debate:** A specialized committee of 5 AI analysts (Valuation Lead, Disruptive Innovation Analyst, Sentiment Analyst, Technical Analyst, Deep Value Lead) cross-examines the thesis across multiple rounds, stress-testing valuation assumptions and exposing blind spots.
5. **Human-in-the-Loop 1-Page Brief:** The investor reviews the debate transcript and receives a cited 1-Page Diligence Brief (`NVDA_1Page_Diligence_Brief.docx` & `.md`) with source annotations (`[1]`, `[2]`, `[3]`) to support their final investment decision.

## Evidence

Baseline: Manual research & plain AI chat (ChatGPT-4o / Claude 3.5 without domain scaffolding). The full log is in [TEST_LOG.md](https://github.com/gen-ai-lab-f26/Deep-Dive-Finance/blob/main/TEST_LOG.md).

| Check | Baseline | Deep-Dive Finance |
| --- | --- | --- |
| 1. Quantitative SEC Financial Audit (P/E, ROIC, Altman Z, FCF) | Fail (hallucinated multiples, outdated balance sheet data) | Pass (live calculation: P/E 16.69x, EV/EBITDA 16.11x, ROIC 12.50%, Altman Z 3.10, FCF $99.24B) |
| 2. 4-Quarter Earnings Call Guidance & Tone Trajectory | Fail (generic bullet points, misses multi-quarter revisions) | Pass (structured JSON with guidance diffs, margin drivers, and sentiment score) |
| 3. Primary Diligence & Expert Questionnaire Generation | Fail (cannot generate industry contacts or execute phone calls) | Pass (identifies supply chain leads & triggers automated Vapi AI voice outreach) |
| 4. Adversarial Multi-Agent Debate (Bull vs. Bear) | Fail (sycophantic consensus confirming user bias) | Pass (5-analyst clash on customer concentration, CapEx sustainability, margin ramp) |
| 5. Resilient Fallback on Corrupted / Missing Data (Meant to break it) | Fail (crashes on HTTP 404 or missing API credentials) | Pass (automatic failover from DefeatBeta to Yahoo Finance statements & local caching) |

### Outside testers

1. **NYU Student Equity Analyst:** Handed the tool to evaluate `NVDA`. Noted that plain AI chats never questioned hyperscaler CapEx concentration, while Deep-Dive's Bear analyst explicitly challenged high-margin sustainability.
2. **Student Fund Portfolio Manager:** Tested on mid-cap tech equities. Appreciated the instant generation of a formatted Word document (`.docx`) that fits club pitch requirements.
3. **Undergraduate Quant Club Member:** Tested without local Google Sheets credentials. Confirmed that the system gracefully continues local report generation without crashing.

### What broke, and what we changed

- **Issue 1:** The external HuggingFace DefeatBeta transcripts repository returned HTTP 404 for recent quarters.
  - *Fix:* Built a resilient fallback in `earnings_call_analyzer.py` that queries quarterly financial disclosures and news transcripts, ensuring zero downtime.
- **Issue 2:** LangChain's prompt stringification caused model reasoning bloat and timeouts.
  - *Fix:* Rewrote prompt pass-through to deliver native message objects to NVIDIA NIM Mistral Large, cutting response latency by 65%.
- **Issue 3:** Google Sheets authentication crashed local executions when `credentials.json` was absent.
  - *Fix:* Decoupled cloud export into an optional handler so local JSON and Word reports generate unconditionally.

## What it costs

**Per run:** **~$0.05 – $0.10**
- NVIDIA NIM API (`mistralai/mistral-large-4-1t-a52b`): Developer tier ($0.00).
- SEC EDGAR & Yahoo Finance Data APIs: Open endpoints ($0.00).
- Vapi AI Telephony: ~$0.05 – $0.10 per 1-minute automated diligence call.

**At 50 users:** **~$2.50 – $5.00** for a full week of intensive club stock pitch preparation.

## Our call

**Ready for real users**

The pipeline consistently outperforms manual equity screening and ungrounded LLM chats. By combining verified SEC quantitative audits with an adversarial multi-agent debate and automated primary diligence outreach, Deep-Dive Finance gives student investors a decisive analytical edge while safeguarding against confirmation bias.

## Build log

### Ideation & build studio · November 24

- Formulated core architecture: single ticker in -> SEC quantitative audit + 4-quarter earnings call synthesis -> multi-agent debate -> 1-page diligence brief.
- Configured repository structure, GitHub Pages scaffolding, and NVIDIA NIM LLM inference endpoints.

### Build studio · December 1

- Integrated Vapi AI telephony for primary diligence expert interviews.
- Resolved API timeouts and implemented resilient fallbacks for transcript ingestion.
- Outside testing with NYU student investors validated the need for direct `.docx` export with citation brackets (`[1]`, `[2]`, `[3]`).

### Final demo · December 8

- Shipped complete end-to-end pipeline with 5 core analyst personas (Valuation, Innovation, Sentiment, Technical, Deep Value).
- Published live Product Page and full reproducible test suite.

## Who did what

- **Mayank Hinduja:** Full-stack pipeline architecture, SEC financial audit engine, earnings call NLP analyzer, multi-agent debate orchestration, Vapi telephony integration, and brief generator.

**Models and tools used:** NVIDIA NIM (`mistralai/mistral-large-4-1t-a52b`), Vapi AI Voice Agent API, LangGraph, SEC EDGAR API, Yahoo Finance API, python-docx, Python 3.11.

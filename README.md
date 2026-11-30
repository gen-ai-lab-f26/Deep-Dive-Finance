# Deep-Dive Finance

> **One line:** Autonomous equity research and adversarial diligence desk for NYU student investment funds, turning a single ticker into verified SEC financials, 4-quarter earnings intelligence, and an evidence-backed Bull vs. Bear debate brief with citations [1]-[5].

- **Team:** Mayank Hinduja (`mh7909@nyu.edu`)
- **Product Page:** `https://gen-ai-lab-f26.github.io/Deep-Dive-Finance/`
- **Course Repository:** `https://github.com/gen-ai-lab-f26/Deep-Dive-Finance`

---

## Architecture & Diligence Pillars

Deep-Dive Finance executes four distinct diligence stages:

1. **Stage 1 — SEC Quantitative Financial Audit (`sec_auditor.py`)**:
   - Ingests official SEC EDGAR 10-K/10-Q balance sheets, income statements, and cash flows.
   - Computes core multiples: P/E, EV/EBITDA, Return on Invested Capital (ROIC), Free Cash Flow, and Altman Z-Score solvency classification.
   - Output: `reports/{ticker}_financials.json`

2. **Stage 2 — Multi-Quarter Earnings Call Intelligence (`earnings_analyzer.py`)**:
   - Ingests sequential quarterly financial disclosures and transcripts across 4 quarters.
   - Evaluates quarter-over-quarter guidance changes, margin drivers, and management tone via NVIDIA NIM (`mistralai/mistral-large-4-1t-a52b`).
   - Output: `reports/{ticker}_ec.json`

3. **Stage 3 — Adversarial Multi-Agent Debate Council (`debate_engine.py`)**:
   - Convenes a 5-analyst investment committee (Valuation Lead, Disruptive Innovation, Sentiment, Technical Momentum, Deep Value / Devil's Advocate).
   - Conducts multi-round adversarial debate contesting hyperscaler CapEx concentration, ROIC decay, and balance sheet resilience.
   - Output: `reports/{ticker}_debate.json`

4. **Stage 4 — 1-Page Diligence Brief Generator (`brief_generator.py`)**:
   - Synthesizes findings into a cited 1-Page Diligence Brief exported in both Markdown (`.md`) and Microsoft Word (`.docx`).
   - Features numbered citations `[1]-[5]`, quick valuation table, executive summary, bull/bear matrix, primary diligence channel checks, and stop-out criteria.
   - Output: `reports/{ticker}_1Page_Diligence_Brief.md` & `.docx`

---

## Installation & Setup

```bash
# Clone the repository
git clone https://github.com/gen-ai-lab-f26/Deep-Dive-Finance.git
cd Deep-Dive-Finance

# Install dependencies
pip install -r requirements.txt

# (Optional) Set up NVIDIA NIM API Key for AI synthesis
cp .env.example .env
# Edit .env and add: NVIDIA_API_KEY=your_key_here
```

---

## Running Deep-Dive Finance

### 1. Unified Pipeline (All 4 Stages)
To run the full end-to-end diligence pipeline on any equity ticker:
```bash
python run_diligence.py --ticker NVDA
```

### 2. Running Individual Diligence Modules
Each module can be executed independently:

```bash
# Stage 1: SEC Quantitative Audit
python sec_auditor.py --ticker NVDA

# Stage 2: 4-Quarter Earnings Intelligence
python earnings_analyzer.py --ticker NVDA

# Stage 3: 5-Agent Adversarial Debate
python debate_engine.py --ticker NVDA

# Stage 4: 1-Page Diligence Brief Export
python brief_generator.py --ticker NVDA
```

---

## Running Unit Tests

The test suite covers financial solvency mathematics, earnings statement parsing, multi-agent debate voting, and citation validation:

```bash
python -m unittest discover -s tests
```

---

## What's in this repo

| File | Description |
| --- | --- |
| `run_diligence.py` | Unified CLI orchestrating Stages 1 through 4 |
| `sec_auditor.py` | Stage 1: SEC EDGAR balance sheet ingestion & Altman Z solvency scoring |
| `earnings_analyzer.py` | Stage 2: 4-quarter earnings call intelligence & guidance tracking |
| `debate_engine.py` | Stage 3: 5-analyst adversarial Bull vs. Bear debate council |
| `brief_generator.py` | Stage 4: 1-Page Diligence Brief generator (`.md` & `.docx`) with citations [1]-[5] |
| `tests/` | Unit test suite (10/10 automated checks passing) |
| `reports/` | Generated JSON reports and 1-Page Diligence Brief artifacts |
| `docs/index.md` | Public GitHub Pages Product Page |
| `INTENT.md` | Product intent, user workflow, and riskiest assumptions |
| `TEST_LOG.md` | Baseline comparisons, 5 checks, outside tester notes, and failure fixes |
| `requirements.txt` | Minimal Python dependencies (`yfinance`, `pandas`, `openai`, `python-docx`) |

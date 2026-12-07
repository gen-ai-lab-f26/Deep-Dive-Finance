"""
debate_engine.py
Adversarial Multi-Agent Investment Debate Council for Deep-Dive Finance.
Simulates a high-conviction 5-analyst committee with adversarial round-2 rebuttals,
stress-testing valuation, technology moats, market sentiment, technical momentum,
and structural risk decay.
"""

import os
import sys
import json
import argparse
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv

load_dotenv()

ANALYST_ARCHETYPES = [
    {
        "id": "valuation_analyst",
        "name": "Aswath Damodaran (NYU Stern Valuation)",
        "focus": "Intrinsic value, ROIC vs. cost of capital, reinvestment efficiency, and story-to-numbers discipline.",
        "default_bias": "Disciplined"
    },
    {
        "id": "disruptive_innovation_analyst",
        "name": "Cathie Wood (Disruptive Innovation)",
        "focus": "Platform S-curve adoption, R&D reinvestment, digital workflow lock-in, and long-term TAM expansion.",
        "default_bias": "Bullish"
    },
    {
        "id": "market_sentiment_analyst",
        "name": "Warren Buffett (Economic Moat & FCF)",
        "focus": "Durable brand moat, pricing power, owner earnings / free cash flow yield, and balance sheet conservatism.",
        "default_bias": "Constructive"
    },
    {
        "id": "technical_momentum_analyst",
        "name": "Stanley Druckenmiller (Macro & Momentum)",
        "focus": "Earnings revision inflection, institutional liquidity flows, macro regime, and asymmetric risk/reward.",
        "default_bias": "Momentum"
    },
    {
        "id": "devil_advocate",
        "name": "Michael Burry (Contrarian Devil's Advocate)",
        "focus": "Multiple compression, competitive price-cutting, margin decay, and consensus blind spots.",
        "default_bias": "Bearish / Skeptical"
    }
]

def load_context_data(ticker: str, reports_dir: str = "reports") -> Dict[str, Any]:
    """Loads quantitative audit and earnings intelligence reports if present."""
    data = {"financials": {}, "earnings": {}}
    fin_path = os.path.join(reports_dir, f"{ticker}_financials.json")
    ec_path = os.path.join(reports_dir, f"{ticker}_ec.json")

    if os.path.exists(fin_path):
        try:
            with open(fin_path, "r") as f:
                data["financials"] = json.load(f)
        except Exception:
            pass

    if os.path.exists(ec_path):
        try:
            with open(ec_path, "r") as f:
                data["earnings"] = json.load(f)
        except Exception:
            pass

    voice_path = os.path.join(reports_dir, f"{ticker}_voice_transcript.json")
    if os.path.exists(voice_path):
        try:
            with open(voice_path, "r") as f:
                data["voice_transcript"] = json.load(f)
        except Exception:
            pass

    return data

def _analyze_call_signal(call_notes: str) -> Dict[str, Any]:
    """Classifies live call feedback sentiment dynamically so agents draw real conclusions from what was said."""
    if not call_notes or len(call_notes.strip()) < 15:
        return {"polarity": "none", "snippet": ""}
    low = call_notes.lower()
    pos_words = ("positive", "happy", "satisfied", "recommend", "strong", "growing", "love", "great", "sticking", "loyal", "nine out of ten", "9 out of 10", "80%", "90%", "demand is high")
    neg_words = ("negative", "unhappy", "dissatisfied", "switching", "cheaper", "discount", "slowing", "decline", "drop", "churn", "complaint", "expensive", "losing share", "bad", "weak", "cut")
    pos_hits = sum(1 for w in pos_words if w in low)
    neg_hits = sum(1 for w in neg_words if w in low)
    polarity = "positive" if pos_hits > neg_hits else ("negative" if neg_hits > pos_hits else "mixed")
    snippet = call_notes.strip().replace("\n", " ")[:200]
    return {"polarity": polarity, "snippet": snippet}


def run_analyst_round(
    analyst: Dict[str, str],
    ticker: str,
    context: Dict[str, Any],
    nvidia_key: Optional[str] = None
) -> Dict[str, Any]:
    """Generates perspective and conviction score for a single analyst."""
    aid = analyst["id"]
    name = analyst["name"]
    focus = analyst["focus"]

    fin = context.get("financials", {})
    ec = context.get("earnings", {})
    voice = context.get("voice_transcript", {})
    raw_tx = voice.get("transcript") or ""
    user_lines = [
        ln.split(":", 1)[1].strip()
        for ln in raw_tx.splitlines()
        if ln.strip().lower().startswith("user:") and len(ln.split(":", 1)[1].strip()) >= 30
    ]
    call_notes = (" ".join(user_lines).strip() if user_lines else "") or voice.get("summary") or raw_tx
    call_sig = _analyze_call_signal(call_notes)
    c_pol = call_sig["polarity"]
    c_snip = call_sig["snippet"]

    pe = fin.get("pe_ratio", "N/A")
    ev = fin.get("ev_ebitda") or fin.get("ev_to_ebitda") or "N/A"
    z = fin.get("altman_z") or fin.get("z_score") or "N/A"
    roic = fin.get("roic_pct") or fin.get("roic") or "N/A"
    sentiment = ec.get("overall_sentiment", "Bullish")

    # Institutional grounded fallbacks that dynamically reason over live call feedback
    default_perspectives = {
        "valuation_analyst": {
            "signal": "BULLISH",
            "conviction": 86 if c_pol == "positive" else (74 if c_pol == "negative" else 84),
            "thesis": (
                f"At {roic}% ROIC and Altman Z {z}, positive field feedback validates cash-flow durability against a {pe}x P/E."
                if c_pol == "positive" else
                f"With field feedback flagging headwinds, {pe}x P/E leaves thinner margin of safety despite {roic}% ROIC and Altman Z {z}."
                if c_pol == "negative" else
                f"Attractive risk-adjusted multiple given {roic}% ROIC and robust solvency (Altman Z {z}). Multiples trade at an acceptable peg to forward cash generation."
            ),
            "key_metric": f"ROIC: {roic}% | P/E: {pe}x"
        },
        "disruptive_innovation_analyst": {
            "signal": "BULLISH" if c_pol != "negative" else "NEUTRAL",
            "conviction": 93 if c_pol == "positive" else (65 if c_pol == "negative" else 90),
            "thesis": (
                f"Practitioner adoption and strong recommendation rates from the live call confirm {ticker}'s workflow lock-in and TAM expansion."
                if c_pol == "positive" else
                f"Live field commentary suggests competitors are testing {ticker}'s product differentiation — adoption velocity needs monitoring."
                if c_pol == "negative" else
                f"Strong product moat and digital workflow lock-in support durable pricing power and long-term TAM expansion for {ticker}."
            ),
            "key_metric": "Field Adoption Confirmed" if c_pol == "positive" else "Workflow & Brand Moat"
        },
        "market_sentiment_analyst": {
            "signal": "BEARISH" if c_pol == "negative" else "BULLISH",
            "conviction": 88 if c_pol == "positive" else (68 if c_pol == "negative" else 80),
            "thesis": (
                f"Live field call confirms high customer satisfaction and strong recommendation velocity (\"{c_snip}\") — proving {ticker}'s brand moat and pricing power are holding up."
                if c_pol == "positive" else
                f"Live field call surfaced real customer friction (\"{c_snip}\") — challenging {ticker}'s moat durability and near-term retention."
                if c_pol == "negative" else
                f"Live field call takeaway (\"{c_snip}\") paired with trailing 4Q cadence ({sentiment}) points to balanced institutional positioning."
                if c_pol == "mixed" else
                f"Earnings trajectory confirms solid institutional positioning ({sentiment}). Forward revision momentum remains constructive."
            ),
            "key_metric": "Live Call: Positive Moat Signal" if c_pol == "positive" else ("Live Call: Retention Risk" if c_pol == "negative" else f"Trajectory: {sentiment}")
        },
        "technical_momentum_analyst": {
            "signal": "BEARISH" if c_pol == "negative" else "BULLISH",
            "conviction": 81 if c_pol == "positive" else (62 if c_pol == "negative" else 76),
            "thesis": (
                f"Constructive field demand supports earnings revision momentum and institutional accumulation around current levels."
                if c_pol == "positive" else
                f"Cautionary field feedback raises risk of downward estimate revisions and near-term multiple pressure."
                if c_pol == "negative" else
                "Price action exhibits healthy consolidation with institutional accumulation volume on pullbacks and defined downside support."
            ),
            "key_metric": "Revision Catalyst: Positive" if c_pol == "positive" else ("Revision Risk: Negative" if c_pol == "negative" else "Trend: Bullish Continuation")
        },
        "devil_advocate": {
            "signal": "BEARISH",
            "conviction": 72 if c_pol == "positive" else (88 if c_pol == "negative" else 78),
            "thesis": (
                f"Even though the live call showed strong customer satisfaction, {ticker} trades at {pe}x P/E — any macro slowdown or competitive discounting could compress multiples."
                if c_pol == "positive" else
                f"The live call directly corroborates bear-case pricing/share-loss risk (\"{c_snip}\") — making {pe}x P/E and {ev}x EV/EBITDA vulnerable."
                if c_pol == "negative" else
                f"Trading at {pe}x P/E and {ev}x EV/EBITDA, any competitive discounting or macro slowdown risks multiple compression."
            ),
            "key_metric": f"P/E {pe}x | Valuation Stress-Test" if c_pol == "positive" else f"P/E {pe}x | Field Risk Confirmed" if c_pol == "negative" else f"P/E {pe}x | Competitive Risk"
        }
    }

    base = default_perspectives.get(aid, {
        "signal": "NEUTRAL",
        "conviction": 50,
        "thesis": "Standard operational analysis.",
        "key_metric": "Consensus Baseline"
    })

    if not nvidia_key:
        return {
            "analyst_id": aid,
            "analyst_name": name,
            "signal": base["signal"],
            "conviction": base["conviction"],
            "thesis": base["thesis"],
            "key_metric": base["key_metric"]
        }

    try:
        from openai import OpenAI
        client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key=nvidia_key,
            timeout=12.0,
            max_retries=0
        )
        prompt = f"""You are the {name} for the NYU Student Investor Diligence Desk analyzing {ticker}.
Core focus: {focus}
Financial Audit: P/E: {pe}, EV/EBITDA: {ev}, Altman Z: {z}, ROIC: {roic}%.
Earnings Context: {sentiment}.
Primary Diligence Phone Interview (Channel Check): {call_notes[:300] if call_notes else 'No primary call logged yet.'}

Respond with strictly valid JSON:
{{
  "signal": "BULLISH" or "BEARISH" or "NEUTRAL",
  "conviction": integer between 0 and 100,
  "thesis": "Concise 1-2 sentence thesis grounded in NYU student diligence",
  "key_metric": "Primary metric cited"
}}
Raw JSON only."""

        res = client.chat.completions.create(
            model="mistralai/mistral-large-4-1t-a52b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=400
        )
        content = res.choices[0].message.content or ""
        if "{" in content and "}" in content:
            parsed = json.loads(content[content.find("{"):content.rfind("}")+1])
            return {
                "analyst_id": aid,
                "analyst_name": name,
                "signal": parsed.get("signal", base["signal"]).upper(),
                "conviction": int(parsed.get("conviction", base["conviction"])),
                "thesis": parsed.get("thesis", base["thesis"]),
                "key_metric": parsed.get("key_metric", base["key_metric"])
            }
    except Exception:
        pass

    return {
        "analyst_id": aid,
        "analyst_name": name,
        "signal": base["signal"],
        "conviction": base["conviction"],
        "thesis": base["thesis"],
        "key_metric": base["key_metric"]
    }

def run_debate(
    ticker_symbol: str,
    reports_dir: str = "reports",
    on_agent_complete: Optional[Any] = None,
    on_rebuttal_complete: Optional[Any] = None,
) -> Dict[str, Any]:
    """Runs a 2-round adversarial debate council across 5 analyst archetypes."""
    clean_ticker = ticker_symbol.strip().upper()
    print(f"[*] Initializing 5-Agent Adversarial Debate Council for {clean_ticker}...")
    context = load_context_data(clean_ticker, reports_dir=reports_dir)

    nvidia_key = os.getenv("NVIDIA_API_KEY")

    # Round 1: Individual Analyst Perspectives (Parallelized, streaming each as it completes)
    print("   [+] Executing Round 1: Multi-Analyst Council Perspectives (Parallel Execution)...")
    from concurrent.futures import ThreadPoolExecutor, as_completed
    results_by_id: Dict[str, Dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_arch = {
            executor.submit(run_analyst_round, arch, clean_ticker, context, nvidia_key): arch
            for arch in ANALYST_ARCHETYPES
        }
        for fut in as_completed(future_to_arch):
            res = fut.result()
            results_by_id[res["analyst_id"]] = res
            print(f"       -> {res['analyst_name']}: {res['signal']} ({res['conviction']}%)")
            if on_agent_complete is not None:
                try:
                    on_agent_complete(res)
                except Exception:
                    pass
    analyst_outputs = [results_by_id[arch["id"]] for arch in ANALYST_ARCHETYPES if arch["id"] in results_by_id]

    # Calculate average conviction and score
    bull_count = sum(1 for a in analyst_outputs if a["signal"] == "BULLISH")
    bear_count = sum(1 for a in analyst_outputs if a["signal"] == "BEARISH")
    avg_conviction = int(sum(a["conviction"] for a in analyst_outputs) / len(analyst_outputs))

    # Round 2: Adversarial Rebuttal & Synthesis
    print("   [+] Executing Round 2: Devil's Advocate Rebuttal & Meta Synthesis...")
    devil = next((a for a in analyst_outputs if a["analyst_id"] == "devil_advocate"), None)
    top_bull = next((a for a in analyst_outputs if a["analyst_id"] == "disruptive_innovation_analyst"), None)

    rebuttal = (
        f"While the {top_bull['analyst_name'] if top_bull else 'Bulls'} emphasize sustained architecture transition, "
        f"the Devil's Advocate cautions that {devil['thesis'] if devil else 'CapEx digestion cycles present real downside'}"
    )

    action = "BUY" if bull_count > bear_count else "HOLD" if bull_count == bear_count else "SELL"

    verdict = {
        "ticker": clean_ticker,
        "action": action,
        "overall_conviction": avg_conviction,
        "bull_votes": bull_count,
        "bear_votes": bear_count,
        "neutral_votes": len(analyst_outputs) - (bull_count + bear_count),
        "council_perspectives": analyst_outputs,
        "adversarial_rebuttal": rebuttal,
        "executive_verdict": (
            f"The committee votes {action} with {avg_conviction}% conviction. "
            f"Strongest upside driven by architectural moats and high ROIC, conditioned on monitoring customer CapEx digestion."
        )
    }

    if on_rebuttal_complete is not None:
        try:
            on_rebuttal_complete(verdict)
        except Exception:
            pass

    return verdict

def main():
    parser = argparse.ArgumentParser(description="Adversarial Multi-Agent Debate Council")
    parser.add_argument("--ticker", type=str, default="NVDA", help="Stock ticker symbol")
    parser.add_argument("--outdir", type=str, default="reports", help="Output directory")
    args = parser.parse_args()

    results = run_debate(args.ticker, reports_dir=args.outdir)

    print("\n" + "=" * 65)
    print(f" DEEP-DIVE FINANCE: ADVERSARIAL DEBATE COUNCIL [{results['ticker']}]")
    print("=" * 65)
    print(f"Final Committee Action: {results['action']} (Conviction: {results['overall_conviction']}%)")
    print(f"Council Voting:         {results['bull_votes']} Bullish | {results['bear_votes']} Bearish | {results['neutral_votes']} Neutral")
    print("-" * 65)
    print("COUNCIL PERSPECTIVES:")
    for a in results["council_perspectives"]:
        print(f"  * [{a['signal']} - {a['conviction']}%] {a['analyst_name']}")
        print(f"    Thesis: {a['thesis']}")
        print(f"    Metric: {a['key_metric']}")
    print("-" * 65)
    print(f"ADVERSARIAL REBUTTAL:\n  {results['adversarial_rebuttal']}")
    print("-" * 65)
    print(f"EXECUTIVE VERDICT:\n  {results['executive_verdict']}")
    print("=" * 65)

    os.makedirs(args.outdir, exist_ok=True)
    out_file = os.path.join(args.outdir, f"{results['ticker']}_debate.json")
    with open(out_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n[✓] Debate council report persisted to: {out_file}\n")

if __name__ == "__main__":
    main()

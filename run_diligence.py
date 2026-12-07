"""
run_diligence.py
Unified Orchestration CLI for Deep-Dive Finance (NYU Student Investor Diligence Desk).
Executes all four diligence pillars sequentially:
  [Stage 1] SEC Quantitative Financial Audit & Solvency Scoring
  [Stage 2] 4-Quarter Earnings Call Intelligence & Guidance Tracking
  [Stage 3] Adversarial Multi-Agent Debate Council (5 Analysts)
  [Stage 4] 1-Page Diligence Brief (.md + .docx) Generation with Citations [1]-[5]
"""

import os
import sys
import argparse
from datetime import datetime

from diligence_db import log_diligence_run, print_history_table, export_history_json, export_history_csv

BANNER = r"""
================================================================================
     _   _ __   ___   _   ____  _             _            _     ____            _    
    | \ | |\ \ / / | | | |  _ \(_)| (_) __ _  ___ _ __   ___ ___ |  _ \  ___  ___| | __
    |  \| | \ V /| | | | | | | | | | | |/ _` |/ _ \ '_ \ / __/ _ \| | | |/ _ \/ __| |/ /
    | |\  |  | | | |_| | | |_| | | | | | (_| |  __/ | | | (_|  __/| |_| |  __/\__ \   < 
    |_| \_|  |_|  \___/  |____/|_|_|_|_|\__, |\___|_| |_|\___\___||____/ \___||___/_|\_\\
                                        |___/                                         
                 NYU STERN STUDENT INVESTOR DILIGENCE DESK
================================================================================
"""

def run_pipeline(ticker: str, outdir: str = "reports") -> None:
    from sec_auditor import audit_financials
    from earnings_analyzer import analyze_earnings
    from debate_engine import run_debate
    from brief_generator import generate_diligence_brief

    clean_ticker = ticker.strip().upper()
    print(BANNER)
    print(f"[*] Commencing automated investment diligence on: {clean_ticker}")
    print(f"[*] Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S EST')}")
    print(f"[*] Output Directory: {os.path.abspath(outdir)}")
    print("=" * 80)

    # Stage 1: SEC Quantitative Audit
    print("\n>>> [STAGE 1/4] SEC EDGAR Quantitative Financial Audit & Solvency Scoring...")
    fin_report = audit_financials(clean_ticker)
    fin_out = os.path.join(outdir, f"{clean_ticker}_financials.json")
    import json
    os.makedirs(outdir, exist_ok=True)
    with open(fin_out, "w") as f:
        json.dump(fin_report, f, indent=2)
    print(f"    [✓] Stage 1 Complete: P/E: {fin_report['pe_ratio']}x | ROIC: {fin_report['roic_pct']}% | Altman Z: {fin_report['altman_z']} ({fin_report['solvency_status']})")
    print(f"    [✓] Saved to: {fin_out}")

    # Stage 2: Earnings Intelligence
    print("\n>>> [STAGE 2/4] 4-Quarter Earnings Call Intelligence & Guidance Tracking...")
    ec_report = analyze_earnings(clean_ticker, limit=4)
    ec_out = os.path.join(outdir, f"{clean_ticker}_ec.json")
    with open(ec_out, "w") as f:
        json.dump(ec_report, f, indent=2)
    print(f"    [✓] Stage 2 Complete: Sentiment: {ec_report['overall_sentiment']} | Quarters: {ec_report['quarters_analyzed']}")
    print(f"    [✓] Saved to: {ec_out}")

    # Stage 3: Multi-Agent Debate
    print("\n>>> [STAGE 3/4] 5-Analyst Adversarial Debate Council & Devil's Advocate...")
    deb_report = run_debate(clean_ticker, reports_dir=outdir)
    deb_out = os.path.join(outdir, f"{clean_ticker}_debate.json")
    with open(deb_out, "w") as f:
        json.dump(deb_report, f, indent=2)
    print(f"    [✓] Stage 3 Complete: Council Action: {deb_report['action']} (Conviction: {deb_report['overall_conviction']}%)")
    print(f"    [✓] Saved to: {deb_out}")

    # Stage 4: 1-Page Diligence Brief
    print("\n>>> [STAGE 4/4] 1-Page Diligence Brief Generation (.md + .docx) with Citations...")
    brief = generate_diligence_brief(clean_ticker, reports_dir=outdir)
    print(f"    [✓] Stage 4 Complete: Recommendation: {brief['recommendation']} ({brief['conviction_score']})")
    print(f"    [✓] Markdown Brief: {brief['md_path']}")
    print(f"    [✓] Word Document:  {brief['docx_path']}")

    # Stage 5: Local Audit Database Logging
    db_path = os.path.join(outdir, "diligence_history.db")
    db_record = {
        "ticker": clean_ticker,
        "company_name": fin_report.get("company_name", clean_ticker),
        "recommendation": brief.get("recommendation", "HOLD"),
        "conviction_score": brief.get("conviction_score", "N/A"),
        "target_price": brief.get("target_price", "N/A"),
        "current_price": fin_report.get("current_price"),
        "pe_ratio": fin_report.get("pe_ratio"),
        "ev_ebitda": fin_report.get("ev_ebitda"),
        "roic_pct": fin_report.get("roic_pct"),
        "altman_z": fin_report.get("altman_z"),
        "solvency_status": fin_report.get("solvency_status"),
        "free_cash_flow": fin_report.get("free_cash_flow"),
        "sentiment": ec_report.get("overall_sentiment"),
        "council_votes": f"{deb_report.get('bull_votes', 0)}B/{deb_report.get('bear_votes', 0)}S",
        "brief_md_path": brief.get("md_path", ""),
        "brief_docx_path": brief.get("docx_path", "")
    }
    run_id = log_diligence_run(db_record, db_path=db_path)
    print(f"    [✓] Audit Logged: Saved to local SQLite database (Record #{run_id})")

    print("\n" + "=" * 80)
    print("                     DILIGENCE SUMMARY DASHBOARD")
    print("=" * 80)
    print(f" Ticker:             {clean_ticker} ({fin_report.get('company_name', clean_ticker)})")
    print(f" Committee Verdict:  {brief['recommendation']} (Target: {brief['target_price']}, Implied: {brief['implied_upside']})")
    print(f" Solvency Health:    Altman Z = {fin_report['altman_z']} -> {fin_report['solvency_status']}")
    print(f" Core Multiples:     P/E: {fin_report['pe_ratio']}x | EV/EBITDA: {fin_report['ev_ebitda']}x | ROIC: {fin_report['roic_pct']}%")
    print(f" Free Cash Flow:     ${fin_report['free_cash_flow'] / 1e9:.2f}B")
    print(f" Citations Tracked:  5 Primary & Secondary References [1]-[5]")
    print(f" Export Artifacts:   {brief['md_path']} | {brief['docx_path']}")
    print(f" Audit Database:     {os.path.abspath(db_path)} (Run #{run_id})")
    print("=" * 80)
    print(f"[✓] All 4 diligence stages completed successfully for {clean_ticker}.\n")

def main():
    parser = argparse.ArgumentParser(description="NYU Student Investor Diligence Desk Runner")
    parser.add_argument("--ticker", type=str, default="NVDA", help="Equity ticker symbol (e.g., NVDA, AAPL)")
    parser.add_argument("--outdir", type=str, default="reports", help="Output directory for generated reports")
    parser.add_argument("--history", action="store_true", help="Display local SQLite diligence audit history table")
    parser.add_argument("--export-history", choices=["json", "csv"], help="Export audit history to JSON or CSV file")
    args = parser.parse_args()

    db_path = os.path.join(args.outdir, "diligence_history.db")
    if args.history:
        print_history_table(db_path=db_path)
        return

    if args.export_history:
        if args.export_history == "json":
            out_f = os.path.join(args.outdir, "diligence_audit_history.json")
            export_history_json(out_f, db_path=db_path)
            print(f"[✓] Exported audit history to: {out_f}")
        else:
            out_f = os.path.join(args.outdir, "diligence_audit_history.csv")
            export_history_csv(out_f, db_path=db_path)
            print(f"[✓] Exported audit history to: {out_f}")
        return

    run_pipeline(args.ticker, outdir=args.outdir)

if __name__ == "__main__":
    main()

"""
sec_auditor.py
Quantitative SEC Financial Audit & Solvency Scoring Engine for Deep-Dive Finance.
Ingests quarterly disclosures, calculates Altman Z, ROIC, and valuation multiples.
"""

import os
import sys
import json
import argparse
from typing import Dict, Any, Optional
import yfinance as yf

def calculate_altman_z(balance_sheet, income_stmt, market_cap: float) -> Optional[float]:
    """
    Computes the Altman Z-Score for financial distress prediction:
    Z = 1.2*A + 1.4*B + 3.3*C + 0.6*D + 1.0*E
    A: Working Capital / Total Assets
    B: Retained Earnings / Total Assets
    C: EBIT / Total Assets
    D: Market Value of Equity / Total Liabilities
    E: Sales / Total Assets
    """
    try:
        if balance_sheet is None or balance_sheet.empty or income_stmt is None or income_stmt.empty:
            return None

        recent_bs = balance_sheet.iloc[:, 0]
        recent_is = income_stmt.iloc[:, 0]

        total_assets = recent_bs.get("Total Assets", 0)
        current_assets = recent_bs.get("Current Assets", recent_bs.get("Total Current Assets", 0))
        current_liabilities = recent_bs.get("Current Liabilities", recent_bs.get("Total Current Liabilities", 0))
        total_liabilities = recent_bs.get("Total Liabilities Net Minority Interest", recent_bs.get("Total Liabilities", 0))
        retained_earnings = recent_bs.get("Retained Earnings", 0)

        ebit = recent_is.get("EBIT", recent_is.get("Operating Income", 0))
        total_revenue = recent_is.get("Total Revenue", 0)

        if not total_assets or total_assets <= 0:
            return None

        working_capital = current_assets - current_liabilities
        a = working_capital / total_assets
        b = retained_earnings / total_assets
        c = ebit / total_assets
        d = market_cap / total_liabilities if total_liabilities and total_liabilities > 0 else 1.0
        e = total_revenue / total_assets

        z_score = 1.2 * a + 1.4 * b + 3.3 * c + 0.6 * d + 1.0 * e
        return round(float(z_score), 2)
    except Exception:
        return None

def calculate_roic(balance_sheet, income_stmt) -> Optional[float]:
    """
    Computes Return on Invested Capital (ROIC):
    ROIC = NOPAT / (Total Debt + Total Equity - Cash)
    """
    try:
        if balance_sheet is None or balance_sheet.empty or income_stmt is None or income_stmt.empty:
            return None

        recent_bs = balance_sheet.iloc[:, 0]
        recent_is = income_stmt.iloc[:, 0]

        ebit = recent_is.get("EBIT", recent_is.get("Operating Income", 0))
        tax_expense = recent_is.get("Tax Provision", 0)
        pretax_income = recent_is.get("Pretax Income", ebit)

        effective_tax_rate = (tax_expense / pretax_income) if pretax_income and pretax_income > 0 else 0.21
        effective_tax_rate = max(0.0, min(0.35, effective_tax_rate))
        nopat = ebit * (1 - effective_tax_rate)

        total_debt = recent_bs.get("Total Debt", 0)
        stockholders_equity = recent_bs.get("Stockholders Equity", 0)
        cash_and_equivalents = recent_bs.get("Cash And Cash Equivalents", 0)

        invested_capital = (total_debt + stockholders_equity) - cash_and_equivalents
        if invested_capital and invested_capital > 0:
            return round(float((nopat / invested_capital) * 100), 2)
        return None
    except Exception:
        return None

def audit_ticker(ticker_symbol: str) -> Dict[str, Any]:
    """
    Audits a single ticker and returns quantitative valuation, solvency, and cash metrics.
    """
    ticker_clean = ticker_symbol.strip().upper()
    print(f"[*] Ingesting financial filings for {ticker_clean}...")
    from datetime import datetime
    try:
        stock = yf.Ticker(ticker_clean)
        info = stock.info or {}
    except Exception as e:
        raise RuntimeError(f"Yahoo Finance fetch failed for {ticker_clean}: {e}")

    current_price = info.get("currentPrice", info.get("regularMarketPrice"))
    market_cap = info.get("marketCap", 0)
    if not current_price and not market_cap:
        raise RuntimeError(f"Yahoo Finance returned empty market data for {ticker_clean}. Check ticker symbol or network.")

    pe_ratio = info.get("trailingPE", info.get("forwardPE", None))
    ev_ebitda = info.get("enterpriseToEbitda", None)
    fcf = info.get("freeCashflow", None)

    # Ingest financial statements
    try:
        bs = stock.balance_sheet
        is_stmt = stock.income_stmt
    except Exception as e:
        raise RuntimeError(f"Yahoo Finance / SEC statement fetch failed for {ticker_clean}: {e}")

    altman_z = calculate_altman_z(bs, is_stmt, market_cap)
    roic = calculate_roic(bs, is_stmt)

    # Solvency health interpretation
    if altman_z is not None:
        if altman_z > 2.99:
            solvency_status = "Safe (Low Bankruptcy Risk)"
        elif altman_z >= 1.81:
            solvency_status = "Grey Zone (Moderate Solvency Risk)"
        else:
            solvency_status = "Distress Zone (High Solvency Risk)"
    else:
        solvency_status = "N/A"

    sec_cik = ticker_clean
    try:
        import requests
        r_cik = requests.get(
            "https://www.sec.gov/files/company_tickers.json",
            headers={"User-Agent": "NYU-Stern-DiligenceDesk/1.0 (mh7909@nyu.edu)"},
            timeout=5,
        )
        if r_cik.status_code == 200:
            for item in r_cik.json().values():
                if str(item.get("ticker", "")).upper() == ticker_clean:
                    sec_cik = str(item["cik_str"]).zfill(10)
                    break
    except Exception:
        pass

    data = {
        "ticker": ticker_clean,
        "company_name": info.get("shortName", ticker_clean),
        "current_price": current_price or 0.0,
        "market_cap": market_cap,
        "pe_ratio": round(pe_ratio, 2) if pe_ratio else None,
        "ev_ebitda": round(ev_ebitda, 2) if ev_ebitda else None,
        "roic_pct": roic,
        "altman_z": altman_z,
        "solvency_status": solvency_status,
        "free_cash_flow": fcf,
        "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "yahoo_url": f"https://finance.yahoo.com/quote/{ticker_clean}",
        "sec_url": f"https://www.sec.gov/edgar/browse/?CIK={sec_cik}",
        "source": "SEC EDGAR & Yahoo Finance"
    }

    return data

audit_financials = audit_ticker

def main():
    parser = argparse.ArgumentParser(description="SEC Quantitative Audit & Solvency Engine")
    parser.add_argument("--ticker", type=str, default="NVDA", help="Stock ticker symbol to audit")
    parser.add_argument("--outdir", type=str, default="reports", help="Output directory for reports")
    args = parser.parse_args()

    results = audit_ticker(args.ticker)

    # Display clean institutional summary
    print("\n" + "=" * 55)
    print(f" DEEP-DIVE FINANCE: FINANCIAL AUDIT [{results['ticker']}]")
    print("=" * 55)
    print(f"Company:       {results['company_name']}")
    print(f"Price:         ${results['current_price']:,.2f}")
    print(f"Market Cap:    ${results['market_cap'] / 1e9:,.2f}B" if results['market_cap'] else "Market Cap:    N/A")
    print(f"P/E Ratio:     {results['pe_ratio']}x" if results['pe_ratio'] else "P/E Ratio:     N/A")
    print(f"EV/EBITDA:     {results['ev_ebitda']}x" if results['ev_ebitda'] else "EV/EBITDA:     N/A")
    print(f"ROIC:          {results['roic_pct']}%" if results['roic_pct'] else "ROIC:          N/A")
    print(f"Altman Z:      {results['altman_z']} ({results['solvency_status']})")
    if results['free_cash_flow']:
        print(f"Free Cash Flow:${results['free_cash_flow'] / 1e9:,.2f}B")
    print("=" * 55)

    os.makedirs(args.outdir, exist_ok=True)
    out_file = os.path.join(args.outdir, f"{args.ticker}_financials.json")
    with open(out_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n[✓] Audit report persisted to: {out_file}\n")

if __name__ == "__main__":
    main()

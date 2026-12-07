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
    import requests as _req

    sec_headers = {"User-Agent": "NYU-Stern-DiligenceDesk/1.0 (mh7909@nyu.edu)"}
    web_headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

    info = {}
    stock = None
    try:
        stock = yf.Ticker(ticker_clean)
        info = stock.info or {}
    except Exception:
        info = {}

    current_price = info.get("currentPrice", info.get("regularMarketPrice"))
    market_cap = info.get("marketCap", 0) or 0
    pe_ratio = info.get("trailingPE", info.get("forwardPE", None))
    ev_ebitda = info.get("enterpriseToEbitda", None)
    fcf = info.get("freeCashflow", None)
    comp_name = info.get("shortName", info.get("longName", ticker_clean))

    # Fallback 0: If live Yahoo stock.info is empty / rate-limited (e.g. on Render cloud IPs),
    # serve the verified cached run for NVDA / ALGN with its exact cached label & date.
    if not current_price and not market_cap:
        cache_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "verified_cache.json")
        if os.path.exists(cache_path):
            try:
                with open(cache_path, "r") as cf:
                    cache_all = json.load(cf)
                if ticker_clean in cache_all:
                    cached_entry = dict(cache_all[ticker_clean])
                    print(f"[*] Live Yahoo rate-limited/empty for {ticker_clean} — serving {cached_entry.get('cache_label', 'cached run')}")
                    return cached_entry
            except Exception:
                pass

    # Fallback 1: yfinance fast_info + Yahoo v8 chart endpoint (crumb-free, cloud-IP friendly)
    if not current_price and stock is not None:
        try:
            fi = stock.fast_info
            current_price = getattr(fi, "last_price", None) or current_price
            if not market_cap:
                market_cap = getattr(fi, "market_cap", 0) or 0
        except Exception:
            pass

    if not current_price:
        try:
            r_chart = _req.get(
                f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker_clean}?interval=1d&range=5d",
                headers=web_headers,
                timeout=8,
            )
            if r_chart.status_code == 200:
                meta = (r_chart.json().get("chart", {}).get("result") or [{}])[0].get("meta", {})
                current_price = meta.get("regularMarketPrice") or meta.get("chartPreviousClose")
                if comp_name == ticker_clean and meta.get("shortName"):
                    comp_name = meta["shortName"]
        except Exception:
            pass

    # Ingest financial statements from yfinance
    bs = None
    is_stmt = None
    if stock is not None:
        try:
            bs = stock.balance_sheet
            is_stmt = stock.income_stmt
        except Exception:
            bs = None
            is_stmt = None

    altman_z = calculate_altman_z(bs, is_stmt, market_cap)
    roic = calculate_roic(bs, is_stmt)

    # Resolve SEC CIK & fallback to live SEC EDGAR XBRL companyfacts when Yahoo Finance is rate-limited on cloud IPs
    sec_cik = ticker_clean
    try:
        r_cik = _req.get(
            "https://www.sec.gov/files/company_tickers.json",
            headers=sec_headers,
            timeout=6,
        )
        if r_cik.status_code == 200:
            for item in r_cik.json().values():
                if str(item.get("ticker", "")).upper() == ticker_clean:
                    sec_cik = str(item["cik_str"]).zfill(10)
                    if comp_name == ticker_clean and item.get("title"):
                        comp_name = str(item["title"]).title()
                    break
    except Exception:
        pass

    if (not market_cap or pe_ratio is None or roic is None or altman_z is None or fcf is None) and sec_cik.isdigit():
        try:
            r_facts = _req.get(
                f"https://data.sec.gov/api/xbrl/companyfacts/CIK{sec_cik}.json",
                headers=sec_headers,
                timeout=12,
            )
            if r_facts.status_code == 200:
                facts_json = r_facts.json()
                us_gaap = facts_json.get("facts", {}).get("us-gaap", {})
                dei = facts_json.get("facts", {}).get("dei", {})

                def _latest_fact(ns: dict, tags: list, unit: str = "USD") -> Optional[float]:
                    for tag in tags:
                        entries = ns.get(tag, {}).get("units", {}).get(unit, [])
                        if not entries:
                            continue
                        # Prefer 10-K annual or latest filed value
                        annual = [e for e in entries if e.get("form") in ("10-K", "10-Q") and e.get("val") is not None]
                        pool = annual if annual else [e for e in entries if e.get("val") is not None]
                        if pool:
                            pool.sort(key=lambda x: (x.get("end", ""), x.get("filed", "")), reverse=True)
                            return float(pool[0]["val"])
                    return None

                def _latest_annual_flow(ns: dict, tags: list) -> Optional[float]:
                    for tag in tags:
                        entries = ns.get(tag, {}).get("units", {}).get("USD", [])
                        if not entries:
                            continue
                        annual_10k = [
                            e for e in entries
                            if e.get("form") == "10-K" and e.get("val") is not None
                            and e.get("frame", "").startswith("CY") and "Q" not in e.get("frame", "")
                        ]
                        if not annual_10k:
                            annual_10k = [e for e in entries if e.get("form") == "10-K" and e.get("val") is not None]
                        if annual_10k:
                            annual_10k.sort(key=lambda x: (x.get("end", ""), x.get("filed", "")), reverse=True)
                            return float(annual_10k[0]["val"])
                    return None

                shares = _latest_fact(dei, ["EntityCommonStockSharesOutstanding"], "shares") or _latest_fact(
                    us_gaap, ["CommonStockSharesOutstanding", "WeightedAverageNumberOfDilutedSharesOutstanding"], "shares"
                )
                if not market_cap and current_price and shares:
                    market_cap = round(float(current_price) * float(shares), 2)

                net_income = _latest_annual_flow(us_gaap, ["NetIncomeLoss"])
                ebit = _latest_annual_flow(us_gaap, ["OperatingIncomeLoss"])
                da = _latest_annual_flow(us_gaap, ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization"]) or 0.0
                revenues = _latest_annual_flow(us_gaap, ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet"])
                op_cf = _latest_annual_flow(us_gaap, ["NetCashProvidedByUsedInOperatingActivities"])
                capex = _latest_annual_flow(us_gaap, ["PaymentsToAcquirePropertyPlantAndEquipment"]) or 0.0
                if fcf is None and op_cf is not None:
                    fcf = op_cf - abs(capex)

                total_assets = _latest_fact(us_gaap, ["Assets"])
                curr_assets = _latest_fact(us_gaap, ["AssetsCurrent"])
                curr_liab = _latest_fact(us_gaap, ["LiabilitiesCurrent"])
                total_liab = _latest_fact(us_gaap, ["Liabilities"])
                retained_earn = _latest_fact(us_gaap, ["RetainedEarningsAccumulatedDeficit"]) or 0.0
                equity = _latest_fact(us_gaap, ["StockholdersEquity"])
                cash = _latest_fact(us_gaap, ["CashAndCashEquivalentsAtCarryingValue"]) or 0.0
                long_debt = _latest_fact(us_gaap, ["LongTermDebtNoncurrent", "LongTermDebt"]) or 0.0

                if pe_ratio is None and market_cap and net_income and net_income > 0:
                    pe_ratio = round(float(market_cap) / float(net_income), 2)
                if ev_ebitda is None and market_cap and ebit and (ebit + da) > 0:
                    ev = float(market_cap) + float(long_debt) - float(cash)
                    ev_ebitda = round(ev / float(ebit + da), 2)
                if roic is None and ebit is not None and equity is not None:
                    ic = float(equity) + float(long_debt) - float(cash)
                    if ic > 0:
                        roic = round((float(ebit) * 0.79 / ic) * 100.0, 2)
                if altman_z is None and total_assets and total_assets > 0 and total_liab and total_liab > 0 and market_cap:
                    wc = (float(curr_assets) - float(curr_liab)) if (curr_assets is not None and curr_liab is not None) else 0.0
                    a = wc / float(total_assets)
                    b = float(retained_earn) / float(total_assets)
                    c = (float(ebit) if ebit is not None else 0.0) / float(total_assets)
                    d = float(market_cap) / float(total_liab)
                    e = (float(revenues) if revenues is not None else 0.0) / float(total_assets)
                    altman_z = round(1.2 * a + 1.4 * b + 3.3 * c + 0.6 * d + 1.0 * e, 2)
        except Exception:
            pass

    if not current_price and not market_cap:
        raise RuntimeError(f"Yahoo Finance and SEC EDGAR returned empty market data for {ticker_clean}. Check ticker symbol or network.")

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

    data = {
        "ticker": ticker_clean,
        "company_name": comp_name,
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

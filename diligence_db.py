"""
diligence_db.py
Local SQLite Audit Database & Run Logger for Deep-Dive Finance.
Stores and catalogs every diligence run locally without requiring Google Sheets.
Provides CLI history queries and CSV/JSON export.
"""

import os
import sqlite3
import json
import csv
from datetime import datetime
from typing import Dict, Any, List, Optional

DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "reports", "diligence_history.db")

def get_connection(db_path: str = DEFAULT_DB_PATH) -> sqlite3.Connection:
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    """Initializes the SQLite audit table."""
    conn = get_connection(db_path)
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS diligence_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                ticker TEXT NOT NULL,
                company_name TEXT,
                recommendation TEXT,
                conviction_score TEXT,
                target_price TEXT,
                current_price REAL,
                pe_ratio REAL,
                ev_ebitda REAL,
                roic_pct REAL,
                altman_z REAL,
                solvency_status TEXT,
                free_cash_flow REAL,
                sentiment TEXT,
                council_votes TEXT,
                brief_md_path TEXT,
                brief_docx_path TEXT
            )
        """)
    conn.close()

def log_diligence_run(data: Dict[str, Any], db_path: str = DEFAULT_DB_PATH) -> int:
    """Logs a completed diligence run into the SQLite database."""
    init_db(db_path)
    conn = get_connection(db_path)
    
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with conn:
        cur = conn.execute("""
            INSERT INTO diligence_runs (
                timestamp, ticker, company_name, recommendation, conviction_score,
                target_price, current_price, pe_ratio, ev_ebitda, roic_pct,
                altman_z, solvency_status, free_cash_flow, sentiment, council_votes,
                brief_md_path, brief_docx_path
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            now_str,
            data.get("ticker", "").upper(),
            data.get("company_name", ""),
            data.get("recommendation", "HOLD"),
            str(data.get("conviction_score", "50")),
            str(data.get("target_price", "N/A")),
            data.get("current_price"),
            data.get("pe_ratio"),
            data.get("ev_ebitda"),
            data.get("roic_pct"),
            data.get("altman_z"),
            data.get("solvency_status", "N/A"),
            data.get("free_cash_flow"),
            data.get("sentiment", "N/A"),
            data.get("council_votes", ""),
            data.get("brief_md_path", ""),
            data.get("brief_docx_path", "")
        ))
        run_id = cur.lastrowid
    conn.close()
    return run_id

def get_history(db_path: str = DEFAULT_DB_PATH, limit: int = 50) -> List[Dict[str, Any]]:
    """Retrieves chronological run history."""
    init_db(db_path)
    conn = get_connection(db_path)
    cur = conn.execute("SELECT * FROM diligence_runs ORDER BY id DESC LIMIT ?", (limit,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

def print_history_table(db_path: str = DEFAULT_DB_PATH, limit: int = 20) -> None:
    """Renders formatted ASCII audit history table to stdout."""
    rows = get_history(db_path, limit=limit)
    if not rows:
        print("\n[*] No diligence history recorded yet in database.")
        print(f"[*] Database file: {os.path.abspath(db_path)}\n")
        return

    print("\n" + "=" * 98)
    print("                     DEEP-DIVE FINANCE: LOCAL DILIGENCE AUDIT LOG")
    print(f"                     Database: {os.path.abspath(db_path)}")
    print("=" * 98)
    header = f"{'ID':<4} | {'TIMESTAMP':<19} | {'TICKER':<6} | {'VERDICT':<13} | {'CONVICTION':<10} | {'ALTMAN Z':<9} | {'ROIC':<8} | {'P/E':<7}"
    print(header)
    print("-" * 98)
    for r in rows:
        alt_z = f"{r['altman_z']:.2f}" if r.get('altman_z') is not None else "N/A"
        roic = f"{r['roic_pct']:.1f}%" if r.get('roic_pct') is not None else "N/A"
        pe = f"{r['pe_ratio']:.1f}x" if r.get('pe_ratio') is not None else "N/A"
        rec = str(r.get('recommendation') or 'HOLD')[:13]
        conv = str(r.get('conviction_score') or 'N/A')[:10]
        
        line = f"{r['id']:<4} | {r['timestamp']:<19} | {r['ticker']:<6} | {rec:<13} | {conv:<10} | {alt_z:<9} | {roic:<8} | {pe:<7}"
        print(line)
    print("=" * 98 + "\n")

def export_history_json(out_file: str, db_path: str = DEFAULT_DB_PATH) -> str:
    """Exports entire history to JSON."""
    rows = get_history(db_path, limit=1000)
    with open(out_file, "w") as f:
        json.dump(rows, f, indent=2)
    return out_file

def export_history_csv(out_file: str, db_path: str = DEFAULT_DB_PATH) -> str:
    """Exports entire history to CSV."""
    rows = get_history(db_path, limit=1000)
    if not rows:
        return out_file
    keys = list(rows[0].keys())
    with open(out_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)
    return out_file

if __name__ == "__main__":
    import sys
    print_history_table()

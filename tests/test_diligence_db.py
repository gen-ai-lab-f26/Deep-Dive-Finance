import unittest
import os
import tempfile
import json
import csv
from diligence_db import (
    init_db,
    log_diligence_run,
    get_history,
    print_history_table,
    export_history_json,
    export_history_csv
)

class TestDiligenceDB(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.temp_dir.name, "test_diligence.db")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_init_db(self):
        init_db(self.db_path)
        self.assertTrue(os.path.exists(self.db_path))
        history = get_history(self.db_path)
        self.assertEqual(len(history), 0)

    def test_log_and_get_history(self):
        sample_record = {
            "ticker": "NVDA",
            "company_name": "NVIDIA Corporation",
            "recommendation": "LONG",
            "conviction_score": "85",
            "target_price": "$165.00",
            "current_price": 138.25,
            "pe_ratio": 45.2,
            "ev_ebitda": 32.1,
            "roic_pct": 58.4,
            "altman_z": 18.5,
            "solvency_status": "Safe Zone",
            "free_cash_flow": 27000000000.0,
            "sentiment": "Bullish",
            "council_votes": "4B/1S",
            "brief_md_path": "/path/to/NVDA_brief.md",
            "brief_docx_path": "/path/to/NVDA_brief.docx"
        }
        run_id = log_diligence_run(sample_record, db_path=self.db_path)
        self.assertEqual(run_id, 1)

        history = get_history(self.db_path)
        self.assertEqual(len(history), 1)
        r = history[0]
        self.assertEqual(r["ticker"], "NVDA")
        self.assertEqual(r["recommendation"], "LONG")
        self.assertEqual(r["conviction_score"], "85")
        self.assertEqual(r["solvency_status"], "Safe Zone")
        self.assertAlmostEqual(r["current_price"], 138.25)
        self.assertAlmostEqual(r["roic_pct"], 58.4)

    def test_export_history_json(self):
        sample_record = {
            "ticker": "AAPL",
            "recommendation": "HOLD",
            "conviction_score": "60",
            "current_price": 225.0
        }
        log_diligence_run(sample_record, db_path=self.db_path)
        json_out = os.path.join(self.temp_dir.name, "export.json")
        export_history_json(json_out, db_path=self.db_path)
        
        self.assertTrue(os.path.exists(json_out))
        with open(json_out, "r") as f:
            data = json.load(f)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["ticker"], "AAPL")

    def test_export_history_csv(self):
        sample_record = {
            "ticker": "MSFT",
            "recommendation": "LONG",
            "conviction_score": "78",
            "current_price": 415.0
        }
        log_diligence_run(sample_record, db_path=self.db_path)
        csv_out = os.path.join(self.temp_dir.name, "export.csv")
        export_history_csv(csv_out, db_path=self.db_path)
        
        self.assertTrue(os.path.exists(csv_out))
        with open(csv_out, "r") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["ticker"], "MSFT")

    def test_print_history_table_empty_and_populated(self):
        print_history_table(self.db_path)
        log_diligence_run({"ticker": "TSLA", "recommendation": "SHORT"}, db_path=self.db_path)
        print_history_table(self.db_path)

if __name__ == "__main__":
    unittest.main()

import unittest
import os
import tempfile
import json
from brief_generator import generate_diligence_brief

class TestBriefGenerator(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.ticker = "NVDA"
        # Mock Stage 1-3 reports in test_dir
        fin_data = {
            "ticker": "NVDA",
            "company_name": "NVIDIA Corporation",
            "current_price": 150.0,
            "pe_ratio": 16.04,
            "ev_ebitda": 14.67,
            "roic_pct": 76.26,
            "altman_z": 5.44,
            "solvency_status": "Safe (Low Bankruptcy Risk)",
            "free_cash_flow": 99241377792
        }
        ec_data = {
            "ticker": "NVDA",
            "overall_sentiment": "Bullish (Sequential Expansion)"
        }
        deb_data = {
            "ticker": "NVDA",
            "action": "BUY",
            "overall_conviction": 85,
            "adversarial_rebuttal": "CapEx concentration risk remains monitored."
        }
        with open(os.path.join(self.test_dir, "NVDA_financials.json"), "w") as f:
            json.dump(fin_data, f)
        with open(os.path.join(self.test_dir, "NVDA_ec.json"), "w") as f:
            json.dump(ec_data, f)
        with open(os.path.join(self.test_dir, "NVDA_debate.json"), "w") as f:
            json.dump(deb_data, f)

    def test_brief_generation_markdown_and_citations(self):
        res = generate_diligence_brief("NVDA", reports_dir=self.test_dir)
        self.assertEqual(res["ticker"], "NVDA")
        self.assertEqual(res["recommendation"], "LONG / BUY")
        self.assertEqual(res["conviction_score"], "85/100")
        self.assertEqual(len(res["citations"]), 5)
        self.assertTrue(os.path.exists(res["md_path"]))

        # Verify Markdown content
        with open(res["md_path"], "r") as f:
            content = f.read()
        self.assertIn("NYU Student Investor Diligence Desk", content)
        self.assertIn("16.04x", content)
        self.assertIn("76.26%", content)
        self.assertIn("5.44 (Safe)", content)
        self.assertIn("[1]", content)
        self.assertIn("[5]", content)

if __name__ == "__main__":
    unittest.main()

import unittest
from unittest.mock import patch
from earnings_analyzer import synthesize_quarter_intelligence, analyze_earnings

class TestEarningsAnalyzer(unittest.TestCase):
    def test_synthesize_quarter_intelligence_fallback_high_margin(self):
        sample_q = {
            "period_end": "2026-07-31",
            "revenue": 96220000000.0,
            "gross_profit": 72150000000.0,
            "operating_income": 63730000000.0,
            "net_income": 59690000000.0,
            "gross_margin_pct": 74.98
        }
        intel = synthesize_quarter_intelligence("NVDA", sample_q, quarter_index=1, nvidia_key=None)
        self.assertEqual(intel["period"], "2026-07-31")
        self.assertEqual(intel["management_tone"], "Constructive & High-Conviction")
        self.assertIn("Revenue: $96.22B", intel["metrics"])
        self.assertIn("Gross Margin: 74.98%", intel["metrics"])
        self.assertIn("guidance", intel)
        self.assertIn("drivers", intel)
        self.assertIn("risks", intel)

    def test_synthesize_quarter_intelligence_fallback_moderate_margin(self):
        sample_q = {
            "period_end": "2026-03-31",
            "revenue": 500000000.0,
            "gross_profit": 200000000.0,
            "operating_income": 50000000.0,
            "net_income": 40000000.0,
            "gross_margin_pct": 40.0
        }
        intel = synthesize_quarter_intelligence("F", sample_q, quarter_index=1, nvidia_key=None)
        self.assertEqual(intel["management_tone"], "Prudent & Operationally Focused")
        self.assertIn("Revenue: $500.0M", intel["metrics"])

    @patch("earnings_analyzer.synthesize_quarter_intelligence")
    @patch("earnings_analyzer.fetch_quarterly_financials")
    def test_analyze_earnings_sequential_expansion(self, mock_fetch, mock_synth):
        mock_fetch.return_value = [
            {"period_end": "2026-07-31", "revenue": 90000000000.0, "gross_profit": 60000000000.0, "operating_income": 50000000000.0, "net_income": 45000000000.0, "gross_margin_pct": 66.67},
            {"period_end": "2026-04-30", "revenue": 80000000000.0, "gross_profit": 55000000000.0, "operating_income": 45000000000.0, "net_income": 40000000000.0, "gross_margin_pct": 68.75}
        ]
        mock_synth.return_value = {
            "period": "2026-07-31",
            "metrics": "mock metrics",
            "management_tone": "Constructive",
            "guidance": "mock guidance",
            "drivers": "mock drivers",
            "risks": "mock risks"
        }
        res = analyze_earnings("TEST_TICKER", limit=2)
        self.assertEqual(res["ticker"], "TEST_TICKER")
        self.assertEqual(res["quarters_analyzed"], 2)
        self.assertEqual(res["overall_sentiment"], "Bullish (Sequential Expansion)")

if __name__ == "__main__":
    unittest.main()

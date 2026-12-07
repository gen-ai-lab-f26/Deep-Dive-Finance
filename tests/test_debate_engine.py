import unittest
from unittest.mock import patch
from debate_engine import ANALYST_ARCHETYPES, run_analyst_round, run_debate

class TestDebateEngine(unittest.TestCase):
    def test_analyst_archetypes_count(self):
        self.assertEqual(len(ANALYST_ARCHETYPES), 5)
        arch_ids = [a["id"] for a in ANALYST_ARCHETYPES]
        self.assertIn("valuation_analyst", arch_ids)
        self.assertIn("disruptive_innovation_analyst", arch_ids)
        self.assertIn("market_sentiment_analyst", arch_ids)
        self.assertIn("technical_momentum_analyst", arch_ids)
        self.assertIn("devil_advocate", arch_ids)

    def test_run_analyst_round_fallback(self):
        arch = ANALYST_ARCHETYPES[0]
        context = {
            "financials": {"pe_ratio": 25.0, "ev_to_ebitda": 18.0, "z_score": 4.5, "roic": 30.0},
            "earnings": {"overall_sentiment": "Bullish"}
        }
        res = run_analyst_round(arch, "NVDA", context, nvidia_key=None)
        self.assertEqual(res["analyst_id"], "valuation_analyst")
        self.assertIn(res["signal"], ["BULLISH", "BEARISH", "NEUTRAL"])
        self.assertIsInstance(res["conviction"], int)
        self.assertTrue(0 <= res["conviction"] <= 100)
        self.assertTrue(len(res["thesis"]) > 0)
        self.assertTrue(len(res["key_metric"]) > 0)

    @patch("debate_engine.run_analyst_round")
    def test_run_debate_majority_buy(self, mock_round):
        mock_round.side_effect = [
            {"analyst_id": "valuation_analyst", "analyst_name": "Valuation", "signal": "BULLISH", "conviction": 85, "thesis": "Cheap.", "key_metric": "P/E 20x"},
            {"analyst_id": "disruptive_innovation_analyst", "analyst_name": "Innovation", "signal": "BULLISH", "conviction": 90, "thesis": "Moat.", "key_metric": "CUDA"},
            {"analyst_id": "market_sentiment_analyst", "analyst_name": "Sentiment", "signal": "BULLISH", "conviction": 80, "thesis": "Upward revisions.", "key_metric": "Beat"},
            {"analyst_id": "technical_momentum_analyst", "analyst_name": "Technicals", "signal": "BULLISH", "conviction": 75, "thesis": "Above 50d MA.", "key_metric": "Trend"},
            {"analyst_id": "devil_advocate", "analyst_name": "Devil", "signal": "BEARISH", "conviction": 70, "thesis": "CapEx risk.", "key_metric": "Concentration"}
        ]
        res = run_debate("NVDA", reports_dir="reports")
        self.assertEqual(res["ticker"], "NVDA")
        self.assertEqual(res["action"], "BUY")
        self.assertEqual(res["bull_votes"], 4)
        self.assertEqual(res["bear_votes"], 1)
        self.assertEqual(res["overall_conviction"], 80)
        self.assertIn("Devil's Advocate", res["adversarial_rebuttal"])
        self.assertIn("votes BUY", res["executive_verdict"])

if __name__ == "__main__":
    unittest.main()

import unittest
import pandas as pd
from sec_auditor import calculate_altman_z, calculate_roic

class TestSECAuditor(unittest.TestCase):
    def test_altman_z_safe_zone(self):
        bs_data = {
            "Total Assets": [1000],
            "Total Current Assets": [500],
            "Total Current Liabilities": [200],
            "Total Liabilities": [300],
            "Retained Earnings": [400]
        }
        is_data = {
            "Operating Income": [150],
            "Total Revenue": [1200]
        }
        bs = pd.DataFrame(bs_data).T
        is_stmt = pd.DataFrame(is_data).T
        z = calculate_altman_z(bs, is_stmt, market_cap=2000)
        self.assertIsNotNone(z)
        self.assertGreater(z, 2.99)

    def test_altman_z_empty_data(self):
        z = calculate_altman_z(None, None, market_cap=1000)
        self.assertIsNone(z)

    def test_roic_calculation(self):
        bs_data = {
            "Total Debt": [200],
            "Stockholders Equity": [800],
            "Cash And Cash Equivalents": [100]
        }
        is_data = {
            "Operating Income": [100],
            "Pretax Income": [100],
            "Tax Provision": [21]
        }
        bs = pd.DataFrame(bs_data).T
        is_stmt = pd.DataFrame(is_data).T
        roic = calculate_roic(bs, is_stmt)
        self.assertIsNotNone(roic)
        self.assertGreater(roic, 0)

if __name__ == "__main__":
    unittest.main()

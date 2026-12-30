import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from analyze_churn import load_and_clean

class TestChurnAnalysis(unittest.TestCase):
    def test_cleaning_and_features(self):
        df=load_and_clean()
        self.assertEqual(len(df),2500)
        self.assertTrue(df.customer_id.is_unique)
        self.assertTrue(df.monthly_charges.notna().all())
        self.assertIn("churn_flag",df.columns)
        self.assertTrue(set(df.churn.unique()).issubset({"Yes","No"}))

if __name__=="__main__": unittest.main()

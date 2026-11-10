import unittest
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from core_engine import compute_user_pulse_score
from auth_engine import AuthEngine

class TestPulse(unittest.TestCase):
    def setUp(self):
        self.test_db = os.path.join(BASE_DIR, "test_accounts.db")
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        self.auth = AuthEngine(self.test_db)

    def tearDown(self):
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_score(self):
        s = compute_user_pulse_score(5, 20, 2)
        self.assertEqual(s["total_score"], 50 + 100 + 100)
        self.assertGreater(s["current_level"], 1)

    def test_social_user_account_and_profile_payload(self):
        # 1. Register social network member
        ok, res = self.auth.register("pulse_creator@pulse.social", "PulseVibe2026", "PulseHero")
        self.assertTrue(ok)
        self.assertIn("token", res)
        self.assertEqual(res["user"]["email"], "pulse_creator@pulse.social")

        # 2. Verify token payload
        ok_v, payload = self.auth.verify_token(res["token"])
        self.assertTrue(ok_v)
        self.assertEqual(payload["email"], "pulse_creator@pulse.social")
        self.assertEqual(payload["tier"], "free")

if __name__ == "__main__":
    unittest.main()

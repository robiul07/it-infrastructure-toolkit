import unittest

from inventory import connect
from network import analyze
from health import snapshot
from log_analyzer import analyze as analyze_logs

class ToolkitTests(unittest.TestCase):
    def test_inventory(self):
        with connect(":memory:") as db:
            db.execute("INSERT INTO assets VALUES (?,?,?,?)", ("A-01","Server","R01","stock"))
            self.assertEqual(db.execute("SELECT status FROM assets").fetchone()[0], "stock")

    def test_good_gateway(self):
        self.assertTrue(analyze("192.0.2.10/24", "192.0.2.1")["gateway_address_valid"])

    def test_wrong_subnet(self):
        self.assertFalse(analyze("192.0.2.10/24", "198.51.100.1")["gateway_address_valid"])

    def test_broadcast(self):
        self.assertFalse(analyze("192.0.2.10/24", "192.0.2.255")["gateway_address_valid"])

    def test_health(self):
        self.assertGreaterEqual(snapshot(".")["disk_total_gib"], 0)
        self.assertIn(snapshot(".")["disk_status"], ("OK", "WARNING"))

    def test_log_alert(self):
        self.assertEqual(analyze_logs([{"event":"failure","account":"lab-user"}]*3),
                         (3, 0, [("lab-user", 3)]))

    def test_log_ignored(self):
        self.assertEqual(analyze_logs([{"event":"unknown","account":"lab-user"}]),
                         (0, 1, []))

if __name__ == "__main__":
    unittest.main()

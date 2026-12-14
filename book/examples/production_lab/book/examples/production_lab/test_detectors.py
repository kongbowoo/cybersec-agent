import unittest
from detectors import dns_rsl_features, ddos_features, pcap_csv_summary

class DetectorTests(unittest.TestCase):
    def test_dns_whitelist(self):
        r = dns_rsl_features(["a.example.org","b.example.org","www.example.org"],
                             "example.org", {"www.example.org"})
        self.assertEqual(r["total_queries"], 2)
        self.assertEqual(r["unique_fqdns"], 2)
    def test_dns_empty(self):
        self.assertEqual(dns_rsl_features([], "example.org")["unique_ratio"], 0)
    def test_dns_invalid_name(self):
        with self.assertRaises(ValueError):
            dns_rsl_features(["x"*254], "example.org")
    def test_dns_size_limit(self):
        with self.assertRaises(ValueError):
            dns_rsl_features(["a.example.org"]*100001, "example.org")
    def test_ddos_review(self):
        self.assertEqual(ddos_features(1000,100,90)["status"], "review")
    def test_ddos_observe(self):
        self.assertEqual(ddos_features(100,100,20)["status"], "observe")
    def test_ddos_bad_baseline(self):
        with self.assertRaises(ValueError):
            ddos_features(100,0,20)
    def test_ddos_bad_drop_counter(self):
        with self.assertRaises(ValueError):
            ddos_features(100,100,20,101)
    def test_pcap_summary(self):
        r = pcap_csv_summary([{"protocol":"TCP","bytes":60},{"protocol":"udp","bytes":80}])
        self.assertEqual(r["packets"], 2)
        self.assertEqual(r["bytes"], 140)
        self.assertEqual(r["protocols"], {"TCP":1,"UDP":1})
    def test_pcap_invalid_bytes(self):
        with self.assertRaises(ValueError):
            pcap_csv_summary([{"protocol":"TCP","bytes":-1}])

if __name__ == "__main__":
    unittest.main()

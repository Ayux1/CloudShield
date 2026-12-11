import unittest
from app import metrics

class TestMetrics(unittest.TestCase):
    def test_gauge(self):
        self.assertIn('cloudshield_up 1\n', metrics())

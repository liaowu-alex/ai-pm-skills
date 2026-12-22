"""Run with python3 test_estimate.py. Rates are synthetic arithmetic examples."""

import json
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path


def run(*options):
    return subprocess.run(
        [sys.executable, str(Path(__file__).with_name("estimate.py")),
         "--tasks", "500", "--input-tokens", "3000", "--output-tokens", "1000",
         "--input-per-million", "20", "--output-per-million", "60", *options],
        text=True, capture_output=True,
    )


class EstimateTests(unittest.TestCase):
    def result(self, *options):
        process = run(*options)
        self.assertEqual(process.returncode, 0, process.stderr)
        return json.loads(process.stdout)

    def test_monthly_volume(self):
        report = self.result()
        self.assertEqual(report["currency"], "USD")
        self.assertEqual(Decimal(report["cost_per_attempt"]), Decimal("0.12"))
        self.assertEqual(Decimal(report["monthly_total"]), 60)
        self.assertIsNone(report["cost_per_accepted_task"])

    def test_preserve_subcent_cost(self):
        report = self.result("--input-per-million", "5", "--output-per-million", "10")
        self.assertEqual(Decimal(report["cost_per_attempt"]), Decimal("0.025"))
        self.assertEqual(Decimal(report["monthly_total"]), Decimal("12.50"))

    def test_retries_and_fixed_cost(self):
        report = self.result("--attempts", "1.1", "--fixed", "5",
                             "--accepted", "400", "--currency", "cny")
        self.assertEqual(report["currency"], "CNY")
        self.assertEqual(Decimal(report["expected_monthly_attempts"]), 550)
        self.assertEqual(Decimal(report["monthly_variable_cost"]), 66)
        self.assertEqual(Decimal(report["monthly_fixed_cost"]), 5)
        self.assertEqual(Decimal(report["monthly_total"]), 71)
        self.assertEqual(Decimal(report["cost_per_accepted_task"]), Decimal("0.1775"))

    def test_no_accepted_tasks(self):
        report = self.result("--tasks", "0", "--fixed", "5", "--accepted", "0")
        self.assertEqual(Decimal(report["monthly_total"]), 5)
        self.assertIsNone(report["cost_per_accepted_task"])

    def test_invalid_values(self):
        for flag, value in [("--tasks", "-1"), ("--input-tokens", "-1"),
                            ("--output-tokens", "0.5"), ("--attempts", "0.9"),
                            ("--fixed", "-1"), ("--input-per-million", "NaN"),
                            ("--output-per-million", "Infinity"), ("--accepted", "501"),
                            ("--accepted", "-1"), ("--currency", "$")]:
            with self.subTest(flag=flag, value=value):
                process = run(flag, value)
                self.assertEqual(process.returncode, 2, process.stderr)
                self.assertEqual(process.stdout, "")


if __name__ == "__main__":
    unittest.main()

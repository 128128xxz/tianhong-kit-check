"""Run these offline checks from the tool folder with python3 -m unittest -v."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import kit_check as kit


ROOT = Path(__file__).resolve().parent
ORDER = ROOT / "examples" / "order.csv"
RECEIVED = ROOT / "examples" / "received.csv"


def cli(*args):
    return subprocess.run([sys.executable, str(ROOT / "kit_check.py"), *map(str, args)],
                          capture_output=True, text=True, check=False)


class KitCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "input.csv"

    def read(self, text, order=False):
        self.path.write_bytes(text.encode("utf-8"))
        return kit.read_counts(self.path, order=order)

    def test_example_json(self):
        run = cli(ORDER, RECEIVED, "--kits", 24, "--json")
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result["complete_kits"], 22)
        self.assertEqual(result["outstanding_kits"], 2)
        self.assertEqual(result["items"][-1], {
            "model": "EA048-21500-220024DU", "per_kit": 1, "required": 24,
            "received": 22, "short": 2, "extra": 0,
        })
        self.assertEqual(result["unexpected"], [
            {"model": "UNLISTED-21V-4A-CRADLE", "received": 2}])

    def test_example_text(self):
        run = cli(ORDER, RECEIVED, "--kits", 24)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("22 of 24", run.stdout)
        self.assertIn("short 2", run.stdout)
        self.assertIn("UNLISTED-21V-4A-CRADLE", run.stdout)

    def test_multiple_units_and_remainders(self):
        result = kit.reconcile({"bolt": 4, "bracket": 2}, {"bolt": 11, "bracket": 8}, 3)
        self.assertEqual(result["complete_kits"], 2)
        self.assertEqual(result["items"][0]["short"], 1)
        self.assertEqual(result["items"][1]["extra"], 2)
        self.assertEqual(result["unexpected"], [])

    def test_missing_model_and_different_case(self):
        result = kit.reconcile({"Part": 1}, {"part": 7}, 5)
        self.assertEqual(result["complete_kits"], 0)
        self.assertEqual(result["items"][0]["short"], 5)
        self.assertEqual(result["unexpected"], [{"model": "part", "received": 7}])

    def test_surplus_does_not_inflate_completion(self):
        result = kit.reconcile({"A": 2}, {"A": 12}, 4)
        self.assertEqual(result["complete_kits"], 4)
        self.assertEqual(result["outstanding_kits"], 0)
        self.assertEqual(result["items"][0]["extra"], 4)

    def test_utf8_bom_crlf_quoted_field_and_repeated_receipts(self):
        text = '\ufeffmodel,quantity\r\n"001,青",4\r\n"001,青",2\r\n 002 ,0\r\n'
        self.assertEqual(self.read(text), {"001,青": 6, "002": 0})

    def test_invalid_orders(self):
        for body in ("A,1\n A ,2", "A,0", "A,-1", "A,0.5", " ,4", "A,2\n\nB,3"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.read("model,per_kit\n" + body, order=True)

    def test_invalid_receipts(self):
        for body in ("", "A,-1", "A,1.5", "A,1e3", "A,", "A,1,2", ",2", "A", "A,1\n\n",
                     "A,1\nmodel,quantity", '"A,1', '"A\nB",1', "A," + "9" * 19):
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.read("model,quantity\n" + body)

    def test_malformed_headers(self):
        for text in ("", "model,qty\nA,2", "quantity,model\n1,A", "model,model\nA,1"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.read(text)

    def test_user_errors_print_only_to_stderr(self):
        for args in [(ORDER, RECEIVED, "--kits", n) for n in ("-1", "2.0", "0")] + [
            (self.path, RECEIVED, "--kits", 2), (ORDER, ORDER, "--kits", 3)]:
            with self.subTest(args=args):
                run = cli(*args, "--json")
                self.assertEqual(run.returncode, 2)
                self.assertEqual(run.stdout, "")
                self.assertNotIn("Traceback", run.stderr)
                self.assertIn("error:", run.stderr)


if __name__ == "__main__":
    unittest.main()

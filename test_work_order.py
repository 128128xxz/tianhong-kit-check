import contextlib
import io
import itertools
import unittest
from work_order import TOOL, PACK, CHARGER, ORDERS, EXPECTED, check, report


class WorkOrders(unittest.TestCase):
    def test_all_six_permutations(self):
        for fields in itertools.permutations(EXPECTED.values()):
            groups, issues = check(fields)
            self.assertEqual(groups, {key: [value] for key, value in EXPECTED.items()})
            self.assertEqual(len(issues), sum(a != b for a, b in zip(fields, EXPECTED.values())))
            self.assertFalse(any(item.startswith("Missing") for item in issues))

    def test_unknowns_and_repeats(self):
        groups, issues = check([TOOL, TOOL, "EA048-21500-220024DX"])
        self.assertEqual(groups["tool"], [TOOL, TOOL])
        self.assertIn("Repeated tool code TH-902", issues)
        self.assertIn("Missing battery TH-69966", issues)
        self.assertIn("Missing charger " + CHARGER, issues)
        self.assertTrue(any(x.startswith("Unknown charger") for x in issues))

    def test_equal_wh(self):
        groups, issues = check([TOOL, "ST-50", CHARGER])
        self.assertEqual(groups["battery"], ["ST-50"])
        self.assertIn("ST-50 differs from ordered battery TH-69966", issues)
        self.assertIn("Missing battery TH-69966", issues)
        self.assertEqual(len(issues), 2)
        _, other = check([TOOL, PACK, "ST-50"])
        self.assertIn("ST-50 in charger column belongs under battery", other)
        self.assertNotIn("Missing battery TH-69966", other)

    def test_blank_fields(self):
        for index in range(3):
            values = list(EXPECTED.values())
            values[index] = None
            _, issues = check(values)
            self.assertEqual(len(issues), 2)
            self.assertTrue(issues[0].startswith("Blank"))
            self.assertTrue(issues[1].startswith("Missing"))

    def test_spacing_and_case(self):
        _, issues = check([" th-902 ", " Th-69966 ", CHARGER.lower()])
        self.assertFalse(issues)

    def test_bad_counts(self):
        for values in [[TOOL], [], [TOOL,PACK,CHARGER,TOOL]]:
            self.assertTrue(check(values)[1])

    def test_output(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            report(ORDERS)
        self.assertEqual(out.getvalue().count("| MATCH"), 1)
        self.assertEqual(out.getvalue().count("| REVIEW"), 4)
        self.assertIn("90 Wh", out.getvalue())


if __name__ == "__main__":
    unittest.main()

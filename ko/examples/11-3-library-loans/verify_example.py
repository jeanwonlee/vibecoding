"""가상 입력의 동일 출력, 계약의 범위, 실제 변경 파일을 확인한다."""
import difflib
import importlib
import json
from pathlib import Path
import io
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent

class ExampleChecks(unittest.TestCase):
    def test_equivalent_valid_inputs(self):
        expected = {"monthly": {"2026-10": 1, "2026-11": 3}, "distinct_books": 2}
        for design in ("coupled", "boundary"):
            for version in ("v1", "v2"):
                with self.subTest(design=design, version=version):
                    report = importlib.import_module(f"{design}_{version}.report")
                    self.assertEqual(report.summarize(ROOT / "data" / f"loans_{version}.csv"), expected)

    def test_header_only_is_empty(self):
        for design in ("coupled", "boundary"):
            for version, header in (("v1", "book_id,loan_date\n"), ("v2", "item_code,checked_out\n")):
                report = importlib.import_module(f"{design}_{version}.report")
                with self.subTest(design=design, version=version), patch("builtins.open", return_value=io.StringIO(header)):
                    self.assertEqual(report.summarize("empty.csv"), {"monthly": {}, "distinct_books": 0})

    def test_book_ids_keep_leading_zeroes(self):
        for version in ("v1", "v2"):
            with self.subTest(version=version):
                source = importlib.import_module(f"boundary_{version}.loan_source")
                loans = source.load_loans(ROOT / "data" / f"loans_{version}.csv")
                self.assertEqual(loans[0].book_id, "0007")
                self.assertEqual(len(loans), 4)
                self.assertEqual(loans[1].borrowed_on.month, 11)

    def test_boundary_rejects_bad_inputs(self):
        fixtures = {
            "v1": ["wrong,loan_date\nx,2026-11-01\n", "book_id,loan_date\n,2026-11-01\n", "book_id,loan_date\n0007,2026-02-30\n"],
            "v2": ["wrong,checked_out\nx,2026/11/01\n", "item_code,checked_out\n,2026/11/01\n", "item_code,checked_out\n0007,2026/02/30\n"],
        }
        for version, examples in fixtures.items():
            source = importlib.import_module(f"boundary_{version}.loan_source")
            for index, data in enumerate(examples):
                with self.subTest(version=version, invalid_case=index), patch("builtins.open", return_value=io.StringIO(data)):
                    with self.assertRaises(ValueError):
                        source.load_loans("bad.csv")

    def test_actual_changed_source_files(self):
        changed = {}
        for design in ("coupled", "boundary"):
            changed[design] = [name for name in ("loan_source.py", "monthly.py", "report.py")
                               if (ROOT / f"{design}_v1" / name).read_bytes() != (ROOT / f"{design}_v2" / name).read_bytes()]
        self.assertEqual(changed["coupled"], ["monthly.py", "report.py"])
        self.assertEqual(changed["boundary"], ["loan_source.py"])

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ExampleChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({design + "_" + version: importlib.import_module(f"{design}_{version}.report").summarize(ROOT / "data" / f"loans_{version}.csv")
                      for design in ("coupled", "boundary") for version in ("v1", "v2")}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() else 1)

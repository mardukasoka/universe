"""Offline acquisition guard tests; no archive requests."""
import io
import unittest
from acquire_webb_benchmark import CAP, NAME, URI, copy_bounded, select_product


class AcquisitionTests(unittest.TestCase):
    def row(self, **changes):
        return dict(productFilename=NAME, dataURI=URI, productType="SCIENCE",
                    calib_level=3, size=4, **{}) | changes

    def test_exact_product(self):
        self.assertEqual(select_product([self.row()]), 4)

    def test_reject_wrong_or_duplicate_product(self):
        for rows in ([], [self.row(dataURI="wrong")], [self.row(calib_level=2)],
                     [self.row(productType="AUXILIARY")], [self.row(), self.row()]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                select_product(rows)

    def test_size_limits(self):
        for size in (0, -1, CAP + 1):
            with self.subTest(size=size), self.assertRaises(ValueError):
                select_product([self.row(size=size)])
        self.assertEqual(select_product([self.row(size=CAP)]), CAP)

    def test_exact_transfer(self):
        out = io.BytesIO()
        copy_bounded(io.BytesIO(b"abcd"), out, 4)
        self.assertEqual(out.getvalue(), b"abcd")

    def test_truncated_and_oversized_transfer(self):
        for payload in (b"abc", b"abcde"):
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                copy_bounded(io.BytesIO(payload), io.BytesIO(), 4)

    def test_invalid_expected_size(self):
        for size in (0, -1, CAP + 1):
            with self.subTest(size=size), self.assertRaises(ValueError):
                copy_bounded(io.BytesIO(), io.BytesIO(), size)


if __name__ == "__main__":
    unittest.main()

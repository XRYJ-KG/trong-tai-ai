import unittest
from pathlib import Path

import trong_tai as t

VD = Path(__file__).parent / "vi-du"


class Kiem(unittest.TestCase):
    def test_so(self):
        self.assertEqual(t.chuan_so("1.200"), "1200")
        self.assertEqual(t.chuan_so("1,200"), "1200")
        self.assertEqual(t.chuan_so("3,50"), "3.5")
        self.assertEqual(t.chuan_so("0.125"), "0.125")

    def test_vi_du_bat_duoc_loi(self):
        report = (VD / "bao-cao.md").read_text("utf-8")
        tep = {(r[0], r[2]) for r in t.kiem_tep(report, VD)}
        self.assertIn(("DUNG", "doanh_thu.py:2"), tep)
        self.assertIn(("SAI", "kiem_thu.py"), tep)
        so = {(r[0], r[2]) for r in t.kiem_so(report, [VD / "so-lieu.csv"])}
        self.assertIn(("DUNG", "1.200"), so)
        self.assertIn(("NGHI", "45"), so)

    def test_phan_quyet(self):
        self.assertEqual(t.doc_phan_quyet('abc [1] ```json\n[{"muc":"SAI","cho":"x","ly_do":"y"}]\n```')[0]["muc"], "SAI")
        self.assertIsNone(t.doc_phan_quyet("ổn cả"))

    def test_khong_mo_link_noi_bo(self):
        self.assertFalse(t._cong_khai("http://127.0.0.1/x"))


if __name__ == "__main__":
    unittest.main()

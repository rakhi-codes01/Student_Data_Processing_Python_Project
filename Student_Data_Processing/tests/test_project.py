
import unittest
import pandas as pd
import numpy as np
from pathlib import Path

from data_loader import load_csv
from data_cleaning import clean_data
from collections_ops import count_frequency, unique_values
from pandas_analysis import assign_grades, prepare_sales


BASE = Path(__file__).resolve().parents[1]


class TestProject(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.students = pd.read_csv(BASE / "data/students.csv")
        cls.sales = pd.read_csv(BASE / "data/sales.csv")
        cls.clean_students, cls.summary = clean_data(cls.students)
        cls.clean_sales, cls.sales_summary = clean_data(cls.sales)
        cls.graded = assign_grades(cls.clean_students)
        cls.processed_sales = prepare_sales(cls.clean_sales)

    def test_01_student_loading(self):
        self.assertEqual(len(self.students), 20)

    def test_02_sales_loading(self):
        self.assertEqual(len(self.sales), 20)

    def test_03_missing_file(self):
        self.assertIsNone(load_csv("nonexistent.csv"))

    def test_04_student_duplicates(self):
        self.assertEqual(len(self.clean_students), 18)

    def test_05_sales_duplicates(self):
        self.assertEqual(len(self.clean_sales), 18)

    def test_06_missing_student_values(self):
        self.assertEqual(self.clean_students.isna().sum().sum(), 0)

    def test_07_missing_sales_values(self):
        self.assertEqual(self.clean_sales.isna().sum().sum(), 0)

    def test_08_invalid_marks(self):
        self.assertTrue(
            self.clean_students["maths"].between(0, 100).all()
        )

    def test_09_invalid_quantity(self):
        self.assertTrue(
            (self.clean_sales["quantity"] >= 0).all()
        )

    def test_10_dictionary_frequency(self):
        result = count_frequency(["CSE", "ECE", "CSE"])
        self.assertEqual(result, {"CSE": 2, "ECE": 1})

    def test_11_unique_departments(self):
        records = self.clean_students.to_dict("records")
        result = unique_values(records, "department")
        self.assertEqual(result, {"CSE", "ECE", "MECH"})

    def test_12_numpy_totals(self):
        marks = np.array([[80, 70, 60], [90, 85, 75]])
        np.testing.assert_array_equal(
            marks.sum(axis=1), [210, 250]
        )

    def test_13_numpy_average(self):
        marks = np.array([[80, 70, 60], [90, 85, 75]])
        np.testing.assert_allclose(
            marks.mean(axis=0), [85, 77.5, 67.5]
        )

    def test_14_numpy_clipping(self):
        marks = np.array([95, 98, 100])
        np.testing.assert_array_equal(
            np.clip(marks + 5, 0, 100), [100, 100, 100]
        )

    def test_15_student_filter(self):
        result = self.graded[self.graded["maths"] > 80]
        self.assertEqual(len(result), 7)

    def test_16_student_sorting(self):
        result = self.graded.sort_values("total", ascending=False)
        self.assertEqual(result.iloc[0]["total"], 281)

    def test_17_department_grouping(self):
        result = self.graded.groupby("department").size()
        self.assertEqual(result["CSE"], 7)

    def test_18_pass_fail(self):
        self.assertEqual(
            (self.graded["result"] == "Pass").sum(), 16
        )
        self.assertEqual(
            (self.graded["result"] == "Fail").sum(), 2
        )

    def test_19_total_revenue(self):
        self.assertAlmostEqual(
            self.processed_sales["revenue"].sum(), 808100
        )

    def test_20_output_files(self):
        files = [
            "student_report.txt",
            "sales_report.txt",
            "data_quality_report.txt",
            "student_analysis.csv",
            "sales_analysis.csv"
        ]

        for filename in files:
            path = BASE / "output" / filename
            self.assertTrue(path.is_file())
            self.assertGreater(path.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()

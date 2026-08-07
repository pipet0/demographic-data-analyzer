import unittest
import pandas as pd
from demographic_data_analyzer import calculate_demographic_data


class DemographicAnalyzerTestCase(unittest.TestCase):
    def setUp(self):
        self.data = calculate_demographic_data(print_data=False)

    def test_race_count(self):
        actual = self.data["race_count"].tolist()
        expected = [27816, 3124, 1039, 311, 271]
        self.assertEqual(
            actual, expected,
            "Expected race_count to be [27816, 3124, 1039, 311, 271]"
        )

    def test_average_age_men(self):
        actual = self.data["average_age_men"]
        expected = 39.4
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for average_age_men."
        )

    def test_percentage_bachelors(self):
        actual = self.data["percentage_bachelors"]
        expected = 16.4
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for percentage_bachelors."
        )

    def test_higher_education_rich(self):
        actual = self.data["higher_education_rich"]
        expected = 46.5
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for higher_education_rich."
        )

    def test_lower_education_rich(self):
        actual = self.data["lower_education_rich"]
        expected = 17.4
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for lower_education_rich."
        )

    def test_min_work_hours(self):
        actual = self.data["min_work_hours"]
        expected = 1
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for min_work_hours."
        )

    def test_rich_percentage(self):
        actual = self.data["rich_percentage"]
        expected = 10.0
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for rich_percentage."
        )

    def test_highest_earning_country(self):
        actual = self.data["highest_earning_country"]
        expected = "Iran"
        self.assertEqual(
            actual, expected,
            "Expected different value for highest_earning_country."
        )

    def test_highest_earning_country_percentage(self):
        actual = self.data["highest_earning_country_percentage"]
        expected = 41.9
        self.assertAlmostEqual(
            actual, expected,
            msg="Expected different value for highest_earning_country_percentage."
        )

    def test_top_IN_occupation(self):
        actual = self.data["top_IN_occupation"]
        expected = "Prof-specialty"
        self.assertEqual(
            actual, expected,
            "Expected different value for top_IN_occupation."
        )


if __name__ == "__main__":
    unittest.main()

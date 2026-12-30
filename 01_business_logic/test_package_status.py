"""
Vealtrix Python Lab
Exercise 01: Unit Testing

Testing the package status business logic.
"""

import unittest

from package_status import get_package_status


class TestPackageStatus(unittest.TestCase):

    def test_active_package(self):
        self.assertEqual(get_package_status(5), "Active")

    def test_running_low(self):
        self.assertEqual(get_package_status(2), "Running low")
        self.assertEqual(get_package_status(1), "Running low")

    def test_completed_package(self):
        self.assertEqual(get_package_status(0), "Completed")

    def test_invalid_value(self):
        self.assertEqual(get_package_status(-1), "Invalid value")


if __name__ == "__main__":
    unittest.main()

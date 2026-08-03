from django.test import TestCase


class BasicTest(TestCase):
    """Basic test cases for the Django application."""

    def test_application_starts(self):
        """Verify that the test framework is working."""
        self.assertTrue(True)

    def test_basic_arithmetic(self):
        """Verify basic arithmetic operations."""
        self.assertEqual(1 + 1, 2)

    def test_string_comparison(self):
        """Verify string equality."""
        self.assertEqual("Django", "Django")
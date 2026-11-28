import unittest
from city_functions import city_country


class TestCities(unittest.TestCase):
    """Tests for the city_country function."""

    def test_city_country(self):
        """Check that a city and country are formatted correctly."""
        formatted_location = city_country("Santiago", "Chile")
        self.assertEqual(formatted_location, "Santiago, Chile")


if __name__ == "__main__":
    unittest.main()
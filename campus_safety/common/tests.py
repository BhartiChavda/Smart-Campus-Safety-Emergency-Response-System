from django.test import SimpleTestCase
from .utils import calculate_haversine_distance

class UtilsTest(SimpleTestCase):
    def test_haversine_distance(self):
        # Distance between two identical points should be 0
        self.assertEqual(calculate_haversine_distance(12.9716, 77.5946, 12.9716, 77.5946), 0.0)
        # Distance with None values should be infinity
        self.assertEqual(calculate_haversine_distance(None, 77.5946, 12.9716, 77.5946), float('inf'))


import unittest
from subnet import calculate_subnet


class TestSubnetCalculator(unittest.TestCase):

    def test_network_address(self):
        result = calculate_subnet("192.168.1.0/26")

        self.assertEqual(result["network"], "192.168.1.0")

    def test_broadcast_address(self):
        result = calculate_subnet("192.168.1.0/26")

        self.assertEqual(result["broadcast"], "192.168.1.63")

    def test_usable_addresses(self):
        result = calculate_subnet("192.168.1.0/26")

        self.assertEqual(result["usable_addresses"], 62)


if __name__ == "__main__":
    unittest.main()

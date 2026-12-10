import unittest
from src.atbc.economics import block_subsidy, COIN

class TestATBCEconomics(unittest.TestCase):
    def test_initial_reward(self):
        self.assertEqual(block_subsidy(0), 50 * COIN)

    def test_first_halving(self):
        self.assertEqual(block_subsidy(210000), 25 * COIN)

    def test_second_halving(self):
        self.assertEqual(block_subsidy(420000), 12 * COIN + COIN // 2)

    def test_negative_height(self):
        with self.assertRaises(ValueError):
            block_subsidy(-1)

if __name__ == "__main__":
    unittest.main()

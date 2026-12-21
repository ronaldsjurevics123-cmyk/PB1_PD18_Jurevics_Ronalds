import unittest

from kalkulators import saskaitit


class TestSaskaitit(unittest.TestCase):
    def test_pozitivi_skaitli(self):
        self.assertEqual(saskaitit(2, 3), 6)

    def test_negativs_skaitlis(self):
        self.assertEqual(saskaitit(-4, 1), -3)

    def test_nulle(self):
        self.assertEqual(saskaitit(0, 7), 7)


if __name__ == "__main__":
    unittest.main()

import unittest

from sales import total


class TestTotal(unittest.TestCase):
    def test_合計を返す(self):
        sales = [
            {"金額": 1000},
            {"金額": 2000},
        ]
        self.assertEqual(total(sales), 3000)

    def test_空のリストは0を返す(self):
        self.assertEqual(total([]), 0)

    def test_1件だけの場合はその金額を返す(self):
        sales = [{"金額": 500}]
        self.assertEqual(total(sales), 500)

    def test_マイナスの金額も合計に含める(self):
        sales = [
            {"金額": 1000},
            {"金額": -300},
        ]
        self.assertEqual(total(sales), 700)


if __name__ == "__main__":
    unittest.main()

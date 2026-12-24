import unittest

from src.portfolio_analyser import (
    calculate_profit,
    calculate_percentage_return,
    calculate_investment,
    calculate_current_value,
    calculate_portfolio_return
)

class TestCalculateProfit(unittest.TestCase):

    def test_profit(self):
        result = calculate_profit(200, 215, 5)

        self.assertEqual(result, 75)

    def test_loss(self):
        result = calculate_profit(200, 180, 5)
        self.assertEqual(result, -100)

    def test_break_even(self):
        result = calculate_profit(200, 200, 5)
        self.assertEqual(result, 0)

    def test_negative_shares(self):
        with self.assertRaises(ValueError):
            calculate_profit(200, 215, -5)

    def test_invalid_purchase_price_type (self):
        with self.assertRaises(TypeError):
            calculate_profit("200", 215, 5)

    def test_boolean_input(self):
        with self.assertRaises(TypeError):
            calculate_profit(True, 215, 5)

    def test_nan_input(self):
        with self.assertRaises(ValueError):
            calculate_profit(float("nan"), 215, 5)

    def test_infinite_input(self):
        with self.assertRaises(ValueError):
            calculate_profit(float("inf"), 215, 5)

class TestCalculatePercentageReturn(unittest.TestCase):

    def test_positive_return(self):
        result = calculate_percentage_return(200, 215)
        self.assertEqual(result, 7.5)

    def test_negative_return(self):
        result = calculate_percentage_return(200, 180)
        self.assertEqual(result, -10)

    def test_total_loss(self):
        result = calculate_percentage_return(200, 0)
        self.assertEqual(result, -100)

    def test_zero_purchase_price(self):
        with self.assertRaises(ValueError):
            calculate_percentage_return(0, 215)

    def test_invalid_data_type(self):
        with self.assertRaises(TypeError):
            calculate_percentage_return("200", 215)

class TestCalculateInvestment(unittest.TestCase):

    def test_normal_investment(self):
        result = calculate_investment(200, 5)
        self.assertEqual(result, 1000)

    def test_zero_purchase_price(self):
        result = calculate_investment(0, 5)
        self.assertEqual(result, 0)

    def test_zero_shares(self):
        result = calculate_investment(200, 0)
        self.assertEqual(result, 0)

    def test_negative_purchase_price(self):
        with self.assertRaises(ValueError):
            calculate_investment(-200, 5)

    def test_negative_shares(self):
        with self.assertRaises(ValueError):
            calculate_investment(200, -5)

    def test_invalid_data_type(self):
        with self.assertRaises(TypeError):
            calculate_investment("200", 5)

class TestCalculateCurrentValue(unittest.TestCase):

    def test_normal_current_value(self):
        result = calculate_current_value(215, 5)
        self.assertEqual(result, 1075)

    def test_zero_current_price(self):
        result = calculate_current_value(0, 5)
        self.assertEqual(result, 0)

    def test_zero_shares(self):
        result = calculate_current_value(215, 0)
        self.assertEqual(result, 0)

    def test_negative_current_price(self):
        with self.assertRaises(ValueError):
            calculate_current_value(-215, 5)

    def test_negative_shares(self):
        with self.assertRaises(ValueError):
            calculate_current_value(215, -5)

    def test_invalid_data_type(self):
        with self.assertRaises(TypeError):
            calculate_current_value("215", 5)

class TestCalculatePortfolioReturn(unittest.TestCase):

    def test_positive_return(self):
        result = calculate_portfolio_return(3300, 3305)
        self.assertAlmostEqual(result, 0.1515, places=4)

    def test_negative_return(self):
        result = calculate_portfolio_return(3300, 3000)
        self.assertAlmostEqual(result, -9.0909, places=4)

    def test_total_loss(self):
        result = calculate_portfolio_return(3300, 0)
        self.assertEqual(result, -100)

    def test_break_even(self):
        result = calculate_portfolio_return(3300, 3300)
        self.assertEqual(result, 0)

    def test_zero_investment(self):
        with self.assertRaises(ValueError):
            calculate_portfolio_return(0, 3305)

    def test_negative_current_value(self):
        with self.assertRaises(ValueError):
            calculate_portfolio_return(3300, -5)

    def test_invalid_data_type(self):
        with self.assertRaises(TypeError):
            calculate_portfolio_return("3300", 3305)
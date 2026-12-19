import pytest
from decimal import Decimal
from pack.src.calc_line_refund import line_refund
from harness.kernel.testing import calc_view

class TestLineRefund:
    def test_normal_price(self):
        v = calc_view(
            snapshot={'orders.lines': [{'price': '3.50', 'qty': 1}]},
            facts={'missing_line': 'some_line'},
            params={},
            vars={},
            now='2026-01-02T10:00:00+00:00'
        )
        # Mock pick to return price and qty from a list
        # We'll patch c.pick; for simplicity, assume calc_view uses fact value as key
        # Here we just test the function directly with a mock
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '3.50', 'qty': 1}}
                return data[fact][field]
        assert line_refund(MockC()) == 350

    def test_multiple_quantity(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '2.00', 'qty': 3}}
                return data[fact][field]
        assert line_refund(MockC()) == 600

    def test_zero_price(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '0.00', 'qty': 5}}
                return data[fact][field]
        assert line_refund(MockC()) == 0

    def test_zero_quantity(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '10.00', 'qty': 0}}
                return data[fact][field]
        assert line_refund(MockC()) == 0

    def test_price_with_decimals(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '1.99', 'qty': 2}}
                return data[fact][field]
        assert line_refund(MockC()) == 398

    def test_negative_price_error(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '-5.00', 'qty': 1}}
                return data[fact][field]
        with pytest.raises(ValueError):
            line_refund(MockC())

    def test_missing_line_fact_error(self):
        class MockC:
            def fact(self, name):
                return None
        with pytest.raises(ValueError):
            line_refund(MockC())

    def test_missing_price_error(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': None, 'qty': 1}}
                return data[fact][field]
        with pytest.raises(ValueError):
            line_refund(MockC())

    def test_invalid_price_format_error(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': 'abc', 'qty': 1}}
                return data[fact][field]
        with pytest.raises(ValueError):
            line_refund(MockC())

    def test_large_price(self):
        class MockC:
            def fact(self, name):
                return 'line1'
            def pick(self, fact, field):
                data = {'line1': {'price': '1234.56', 'qty': 100}}
                return data[fact][field]
        assert line_refund(MockC()) == 12345600
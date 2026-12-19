from datetime import timezone, datetime
from decimal import Decimal

from pack.src.calc_line_refund import line_refund
from harness.kernel.testing import calc_view


def test_simple():
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'cream', 'price': '3.50', 'qty': 1}
                ]
            }
        },
        facts={'missing_line': 'cream'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 350


def test_multiple_qty():
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'milk', 'price': '2.00', 'qty': 3}
                ]
            }
        },
        facts={'missing_line': 'milk'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 600


def test_rounding():
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'bread', 'price': '1.235', 'qty': 1}
                ]
            }
        },
        facts={'missing_line': 'bread'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 124


def test_line_not_found():
    import pytest
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'butter', 'price': '1.00', 'qty': 1}
                ]
            }
        },
        facts={'missing_line': 'cheese'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)


def test_missing_fact():
    import pytest
    v = calc_view(
        snapshot={
            'orders': {
                'lines': []
            }
        },
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)


def test_missing_price():
    import pytest
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'eggs', 'qty': 1}
                ]
            }
        },
        facts={'missing_line': 'eggs'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)


def test_missing_qty():
    import pytest
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'juice', 'price': '2.50'}
                ]
            }
        },
        facts={'missing_line': 'juice'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)


def test_zero_qty():
    v = calc_view(
        snapshot={
            'orders': {
                'lines': [
                    {'item': 'water', 'price': '1.00', 'qty': 0}
                ]
            }
        },
        facts={'missing_line': 'water'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 0
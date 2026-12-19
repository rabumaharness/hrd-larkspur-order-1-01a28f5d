import pytest
from pack.src.calc_line_refund import line_refund
from harness.kernel.testing import calc_view

def test_basic_refund():
    v = calc_view(
        snapshot={
            'orders.lines': [
                {'item': 'item1', 'price': '3.50', 'qty': 1}
            ]
        },
        facts={'missing_line': 'item1'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 350

def test_refund_with_qty():
    v = calc_view(
        snapshot={
            'orders.lines': [
                {'item': 'item2', 'price': '2.00', 'qty': 5}
            ]
        },
        facts={'missing_line': 'item2'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 1000

def test_refund_with_zero_qty():
    v = calc_view(
        snapshot={
            'orders.lines': [
                {'item': 'item3', 'price': '1.00', 'qty': 0}
            ]
        },
        facts={'missing_line': 'item3'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert line_refund(v) == 0

def test_fractional_price_rounding():
    v = calc_view(
        snapshot={
            'orders.lines': [
                {'item': 'item4', 'price': '3.456', 'qty': 2}
            ]
        },
        facts={'missing_line': 'item4'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    result = line_refund(v)
    # 3.456 * 100 = 345.6 -> round to 346, times 2 = 692
    assert result == 692

def test_missing_fact():
    v = calc_view(
        snapshot={
            'orders.lines': [{'item': 'x', 'price': '1.00', 'qty': 1}]
        },
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)

def test_line_not_found():
    v = calc_view(
        snapshot={
            'orders.lines': [{'item': 'other', 'price': '1.00', 'qty': 1}]
        },
        facts={'missing_line': 'nonexistent'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)

def test_invalid_price():
    v = calc_view(
        snapshot={
            'orders.lines': [{'item': 'a', 'price': 'abc', 'qty': 1}]
        },
        facts={'missing_line': 'a'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)

def test_missing_lines_snapshot():
    v = calc_view(
        snapshot={},
        facts={'missing_line': 'x'},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        line_refund(v)

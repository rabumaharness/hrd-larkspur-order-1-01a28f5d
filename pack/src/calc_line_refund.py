import math

def line_refund(c):
    try:
        line_id = c.fact('missing_line')
    except Exception:
        raise ValueError('missing_line fact missing')
    orders = c.path('orders.lines')
    if not isinstance(orders, list):
        raise ValueError('orders.lines not a list')
    line_data = None
    for item in orders:
        if item.get('item') == line_id:
            line_data = item
            break
    if line_data is None:
        raise ValueError('line not found')
    price_str = line_data.get('price')
    qty = line_data.get('qty')
    if price_str is None or qty is None:
        raise ValueError('price or qty missing')
    try:
        price_cents = int(round(float(price_str) * 100))
    except (ValueError, TypeError):
        raise ValueError('invalid price')
    if not isinstance(qty, int):
        raise ValueError('qty not int')
    return price_cents * qty
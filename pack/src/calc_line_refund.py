import math

def line_refund(c):
    try:
        missing_line_item = c.fact('missing_line')
    except Exception:
        raise ValueError("missing_line fact is required")
    lines = c.path('orders.lines')
    if not lines:
        raise ValueError("orders.lines not found")
    found = None
    for line in lines:
        line_id = line.get('item')
        if line_id == missing_line_item:
            found = line
            break
    if found is None:
        raise ValueError(f"Line with item {missing_line_item} not found")
    price_str = found.get('price')
    if price_str is None:
        raise ValueError("price missing in line")
    try:
        price_cents = int(round(float(price_str) * 100))
    except (ValueError, TypeError):
        raise ValueError(f"Invalid price: {price_str}")
    qty = found.get('qty', 1)
    return price_cents * qty

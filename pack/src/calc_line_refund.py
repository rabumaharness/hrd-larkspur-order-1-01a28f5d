def line_refund(c):
    pick_fact = c.fact('missing_line')
    if pick_fact is None:
        raise ValueError('missing_line fact is missing')
    try:
        line_record = c.pick(pick_fact, 'price'), c.pick(pick_fact, 'qty')
    except Exception:
        raise ValueError('Could not retrieve line record from pick')
    price_str = line_record[0]
    qty = line_record[1]
    if price_str is None or qty is None:
        raise ValueError('Price or quantity missing from line')
    try:
        from decimal import Decimal
        price_decimal = Decimal(price_str)
    except Exception:
        raise ValueError(f'Invalid price format: {price_str}')
    if price_decimal < 0:
        raise ValueError('Price cannot be negative')
    cents = int(round(price_decimal * Decimal(100)))
    return cents * qty
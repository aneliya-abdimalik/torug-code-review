def average_valid_measurements(values):
    total = 0.0
    count = 0

    for v in values:
        if v is None:
            continue
        try:
            num = float(v)
        except (TypeError, ValueError):
            continue
        if isinstance(v, bool):
            continue
        total += num
        count += 1

    if count == 0:
        return None
    return total / count

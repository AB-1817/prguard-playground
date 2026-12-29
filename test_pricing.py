from pricing import apply_discount

def test_apply_discount_normal():
    assert apply_discount(100, 20, min_total=10.0) == 80.0

def test_apply_discount_clamps():
    assert apply_discount(100, 95, min_total=10.0) == 10.0

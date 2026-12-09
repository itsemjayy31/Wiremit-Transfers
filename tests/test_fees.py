from decimal import Decimal

from app.fees import calculate_fee


def test_fee_for_10_dollars():
    assert calculate_fee(Decimal("10")) == Decimal("2.00")


def test_fee_for_50_dollars():
    assert calculate_fee(Decimal("50")) == Decimal("2.00")


def test_fee_for_66_67_dollars():
    assert calculate_fee(Decimal("66.67")) == Decimal("2.00")


def test_fee_for_100_dollars():
    assert calculate_fee(Decimal("100")) == Decimal("3.00")


def test_fee_for_1000_dollars():
    assert calculate_fee(Decimal("1000")) == Decimal("30.00")

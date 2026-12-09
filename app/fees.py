from decimal import Decimal, ROUND_HALF_UP


def calculate_fee(amount: Decimal) -> Decimal:
    """
    Calculate a 3% transfer fee.
    The minimum fee is $2.00.
    """
    fee = amount * Decimal("0.03")

    return max(
        Decimal("2.00"),
        fee.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    )

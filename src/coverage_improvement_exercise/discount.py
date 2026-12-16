"""
Discount calculation module.

This module provides functions for calculating discounts based on
membership status and coupon codes.
"""


def calculate_discount(amount: float, is_member: bool, coupon_code: str | None) -> float:
    """
    Calculate the discount amount based on membership and coupon.

    Args:
        amount: The original purchase amount (must be positive)
        is_member: Whether the customer is a member (10% discount)
        coupon_code: Optional coupon code for additional discount

    Returns:
        The discount amount (not the final price)

    Raises:
        ValueError: If amount is not positive

    Examples:
        >>> calculate_discount(100, True, None)
        10.0
        >>> calculate_discount(100, False, "SAVE20")
        20.0
    """
    if amount <= 0:
        raise ValueError("Amount must be positive")

    discount = 0.0

    # Member discount: 10%
    if is_member:
        discount += 0.10

    # Coupon discounts
    if coupon_code is not None:
        if coupon_code == "SAVE20":
            discount += 0.20
        elif coupon_code == "SAVE10":
            discount += 0.10
        elif coupon_code.startswith("VIP"):
            if is_member:
                discount += 0.30  # VIP members get 30%
            else:
                discount += 0.15  # Non-members get 15%
        elif coupon_code == "LOYALTY":
            if is_member:
                discount += 0.25
            # Non-members can't use LOYALTY code

    # Cap discount at 50%
    if discount > 0.50:
        discount = 0.50

    return amount * discount

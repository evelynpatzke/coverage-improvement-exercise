"""
Tests for the discount module.

STARTER TESTS - With branch coverage, these reach 41% for discount.py.
Your task: Add more tests until src/ reaches 85% or more.

Run with: uv run pytest --cov=src --cov-branch --cov-report=term-missing
"""

import pytest
from coverage_improvement_exercise.discount import calculate_discount


class TestCalculateDiscountBasic:
    """Basic tests for calculate_discount function."""

    def test_member_no_coupon(self):
        """Test that members get 10% discount without coupon."""
        result = calculate_discount(100, is_member=True, coupon_code=None)
        assert result == 10.0  # 10% of 100

    def test_nonmember_no_coupon(self):
        """Test that non-members get no discount without coupon."""
        result = calculate_discount(100, is_member=False, coupon_code=None)
        assert result == 0.0

    def test_save20_coupon(self):
        """Test SAVE20 coupon gives 20% discount."""
        result = calculate_discount(100, is_member=False, coupon_code="SAVE20")
        assert result == 20.0  # 20% of 100


# =============================================================================
# TODO: Add more tests for calculate_discount to achieve higher coverage
# =============================================================================
#
# Hints - Lines that are likely NOT covered by starter tests:
#
# 1. What happens with invalid (zero or negative) amount?
# 2. What about the SAVE10 coupon?
# 3. What about VIP coupons for members vs non-members?
# 4. What about the LOYALTY coupon?
# 5. Can the discount ever exceed 50%? If a line stays red whatever you try,
#    ask the questions from slide 39: Is a test missing? Is the code superfluous?
#
# Remember:
# - Test names should describe what they test
# - Use descriptive assertion messages
# - Each test should focus on one scenario
#
# =============================================================================


class TestCalculateDiscountAdvanced:
    """Added Tests for exercise"""
    def test_negative_amount(self):
        with pytest.raises(ValueError):
            calculate_discount(amount=-1, is_member=False, coupon_code=None)
    
    def test_coupon_save10(self):
        result = calculate_discount(amount=10, is_member=False, coupon_code="SAVE10")
        assert result == 1 # 10 * 0.10

    def test_coupon_vip(self):
        result = calculate_discount(amount=10, is_member=False, coupon_code="VIP")
        assert result == 1.5 # 10 * 0.15

    def test_coupon_vip_and_member(self):
        result = calculate_discount(amount=10, is_member=True, coupon_code="VIP")
        assert result == 4 # 10 * (0.10 + 0.30)

    def test_coupon_loyalty_for_member(self):
        result = calculate_discount(amount=10, is_member=True, coupon_code="LOYALTY")
        assert result == 3.5 # 10 * (0.10 + 0.25)

    def test_coupon_loyalty_for_non_member(self):
        result = calculate_discount(amount=10, is_member=False, coupon_code="LOYALTY")
        assert result == 0

    def test_undefined_coupon(self):
        result = calculate_discount(amount=10, is_member=False, coupon_code="Banana")
        assert result == 0
"""
Tests for the sales module.

STARTER TESTS - With branch coverage, these reach 61% for sales.py.
Your task: Add more tests until src/ reaches 85% or more.

Run with: uv run pytest --cov=src --cov-branch --cov-report=term-missing
"""

import pytest
from coverage_improvement_exercise.sales import analyze_sales_data


class TestAnalyzeSalesDataBasic:
    """Basic tests for analyze_sales_data function."""

    def test_simple_sale(self):
        """Test basic sales calculation with one product."""
        sales = [
            {
                "products": [
                    {"name": "Widget", "price": 25.0, "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "regular",
                "region": "US",
            }
        ]
        result = analyze_sales_data(sales)
        assert result["total_revenue"] == 100.0  # 25 * 4 * 1.0
        assert result["product_count"] == 1

    def test_empty_sales_list(self):
        """Test with empty sales list returns zeros."""
        result = analyze_sales_data([])
        assert result["total_revenue"] == 0
        assert result["product_count"] == 0


# =============================================================================
# TODO: Add more tests for analyze_sales_data to achieve higher coverage
# =============================================================================
#
# This function has NESTED LOOPS with many conditions. Think about:
#
# OUTER LOOP (iterating over sales):
# 1. What if a sale has no "products" key?
# 2. What if a sale has an empty products list?
# 3. What about different customer_type values (wholesale, premium, regular)?
# 4. What if region is missing?
#
# INNER LOOP (iterating over products):
# 5. What if a product is missing "price" or "quantity"?
# 6. What if quantity is below min_quantity threshold?
# 7. What happens with category_filter parameter?
# 8. What if revenue is zero or negative?
# 9. What about high-value products (revenue > 100)?
# 10. What about very high-value products (revenue > 1000)?
# 11. What happens when category already exists in breakdown vs first time?
#
# EDGE CASES:
# 12. What if sales is None?
# 13. What if no products match the filter criteria?
# 14. What about products without a category (should default to "uncategorized")?
#
# Remember:
# - Each condition creates a branch that needs coverage
# - continue statements skip to next iteration - test those paths!
# - Test both True AND False outcomes of each if-statement
#
# =============================================================================

class TestAnalyzeSalesDataAdvanced:
    def test_sale_is_none(self):
        with pytest.raises(ValueError):
            analyze_sales_data(sales=None)

    def test_products_not_in_sale(self):
        sales = [{
            "products" : [],
            "customer_type": "regular",
            "region": "US"}
            ]
        result = analyze_sales_data(sales)
        assert "Sale record missing products" in result["alerts"]

    def test_customer_type_wholesale(self):
        sales = [
            {
                "products": [
                    {"name": "Widget", "price": 25.0, "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "wholesale",
                "region": "US",
            }
        ]
        # revenue = price * quantity * multiplier
        result = analyze_sales_data(sales)
        assert result["total_revenue"] == pytest.approx(85.0)

    def test_customer_type_premium(self):
        sales = [
            {
                "products": [
                    {"name": "Widget", "price": 25.0, "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "premium",
                "region": "US",
            }
        ]
        # revenue = price * quantity * multiplier
        result = analyze_sales_data(sales)
        assert result["total_revenue"] == pytest.approx(95.0)

    def test_price_not_in_product(self):
        sales = [
            {
                "products": [
                    {"name": "Widget", "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "regular",
                "region": "US",
            }
        ]
        # revenue = price * quantity * multiplier
        result = analyze_sales_data(sales)
        assert "Invalid product in US sale" in result["alerts"]

    def test_quantity_lesser_than_min_quantity(self):
        sales = [
            {
                "products": [
                    {"name": "Widget", "price": 25.0, "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "regular",
                "region": "US",
            }
        ]
        result = analyze_sales_data(sales, min_quantity=5)
        assert result["total_revenue"] == 0

    def test_category_filter_is_not_none(self):
        sales = [
            {
                "products": [
                    {"name": "Widget", "price": 25.0, "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "regular",
                "region": "US",
            }
        ]
        result = analyze_sales_data(sales, category_filter="fruit")
        assert result["total_revenue"] == 0

    def test_category_filter_is_not_none_and_equals_category(self):
        sales = [
            {
                "products": [
                    {"name": "Widget", "price": 25.0, "quantity": 4, "category": "electronics"}
                ],
                "customer_type": "regular",
                "region": "US",
            }
        ]
        result = analyze_sales_data(sales, category_filter="electronics")
        assert result["total_revenue"] == 100
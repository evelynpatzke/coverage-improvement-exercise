"""
Sales data analysis module.

This module provides functions for analyzing sales data with filtering
and aggregation capabilities.
"""


def analyze_sales_data(
    sales: list[dict], min_quantity: int = 1, category_filter: str | None = None
) -> dict:
    """
    Analyze sales data to compute statistics with filtering options.

    This function processes a list of sales records, applies filters,
    and computes various statistics. It demonstrates nested loops with
    multiple conditions - a common pattern in data processing.

    Args:
        sales: List of sale records, each containing:
            - "products": list of dicts with "name", "price", "quantity", "category"
            - "customer_type": "regular", "premium", or "wholesale"
            - "region": geographic region string
        min_quantity: Minimum quantity threshold for including a product (default: 1)
        category_filter: If provided, only include products in this category

    Returns:
        Dictionary with:
            - "total_revenue": sum of (price * quantity) for included products
            - "product_count": number of distinct products included
            - "high_value_count": products with revenue > 100
            - "category_breakdown": dict mapping category to revenue
            - "alerts": list of warning messages

    Raises:
        ValueError: If sales is None

    Examples:
        >>> sales = [{"products": [{"name": "A", "price": 10, "quantity": 5, "category": "electronics"}], "customer_type": "regular", "region": "US"}]
        >>> result = analyze_sales_data(sales)
        >>> result["total_revenue"]
        50
    """
    if sales is None:
        raise ValueError("Sales data cannot be None")

    if not sales:
        return {
            "total_revenue": 0,
            "product_count": 0,
            "high_value_count": 0,
            "category_breakdown": {},
            "alerts": [],
        }

    total_revenue = 0
    product_count = 0
    high_value_count = 0
    category_breakdown: dict[str, float] = {}
    alerts: list[str] = []

    for sale in sales:
        # Skip sales without products
        if "products" not in sale or not sale["products"]:
            alerts.append("Sale record missing products")
            continue

        customer_type = sale.get("customer_type", "regular")
        region = sale.get("region", "unknown")

        # Apply customer-type based multiplier
        if customer_type == "wholesale":
            multiplier = 0.85  # 15% wholesale discount
        elif customer_type == "premium":
            multiplier = 0.95  # 5% premium discount
        else:
            multiplier = 1.0  # Regular price

        for product in sale["products"]:
            # Validate product structure
            if "price" not in product or "quantity" not in product:
                alerts.append(f"Invalid product in {region} sale")
                continue

            quantity = product["quantity"]
            price = product["price"]
            category = product.get("category", "uncategorized")

            # Apply quantity filter
            if quantity < min_quantity:
                continue

            # Apply category filter if specified
            if category_filter is not None:
                if category != category_filter:
                    continue

            # Calculate revenue for this product
            revenue = price * quantity * multiplier

            # Skip products with zero or negative revenue
            if revenue <= 0:
                alerts.append(f"Non-positive revenue for {product.get('name', 'unknown')}")
                continue

            total_revenue += revenue
            product_count += 1

            # Track high-value products
            if revenue > 100:
                high_value_count += 1

            # Update category breakdown
            if category in category_breakdown:
                category_breakdown[category] += revenue
            else:
                category_breakdown[category] = revenue

            # Special alert for very high value items
            if revenue > 1000:
                if customer_type != "wholesale":
                    alerts.append(f"High-value sale ({revenue}) in {region} - verify pricing")

    # Final validation
    if product_count == 0 and len(alerts) == 0:
        alerts.append("No products matched the filter criteria")

    return {
        "total_revenue": total_revenue,
        "product_count": product_count,
        "high_value_count": high_value_count,
        "category_breakdown": category_breakdown,
        "alerts": alerts,
    }

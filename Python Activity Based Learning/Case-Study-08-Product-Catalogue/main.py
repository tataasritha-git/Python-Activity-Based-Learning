# Case Study 08: Product Catalogue Audit
# Original assignment: Project 49 - Tuple-Based Product Catalogue Audit

def audit_catalogue(catalogue, replenishment_threshold):
    """Validate product tuples and return audit information."""
    seen_ids = []
    valid_products = []
    invalid_records = []
    replenishment_list = []
    total_inventory_value = 0.0

    for position, record in enumerate(catalogue, start=1):
        reason = ""

        if not isinstance(record, tuple) or len(record) != 3:
            reason = "Record must be a tuple containing exactly 3 fields."
        else:
            product_id, price, stock = record

            if not isinstance(product_id, str) or not product_id.strip():
                reason = "Product ID must be a non-empty string."
            elif product_id in seen_ids:
                reason = "Duplicate product ID."
            elif isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
                reason = "Price must be a positive number."
            elif isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
                reason = "Stock quantity must be a non-negative integer."

        if reason:
            invalid_records.append((position, record, reason))
            continue

        seen_ids.append(product_id)
        valid_products.append(record)
        item_value = price * stock
        total_inventory_value += item_value

        if stock < replenishment_threshold:
            replenishment_list.append(record)

    return valid_products, invalid_records, replenishment_list, total_inventory_value


def display_report(catalogue, threshold):
    valid, invalid, replenishment, total_value = audit_catalogue(
        catalogue, threshold
    )

    print("\n========== PRODUCT CATALOGUE AUDIT ==========")
    print(f"Replenishment threshold: {threshold} units")

    print("\nVALID PRODUCTS")
    if valid:
        print(f"{'Product ID':<15}{'Price (₹)':>12}{'Stock':>10}{'Value (₹)':>15}")
        print("-" * 52)
        for product_id, price, stock in valid:
            print(f"{product_id:<15}{price:>12.2f}{stock:>10}{price * stock:>15.2f}")
    else:
        print("No valid product records.")

    print("\nINVALID RECORDS")
    if invalid:
        for position, record, reason in invalid:
            print(f"Record {position}: {record} -> {reason}")
    else:
        print("No invalid records found.")

    print("\nITEMS REQUIRING REPLENISHMENT")
    if replenishment:
        for product_id, price, stock in replenishment:
            print(f"{product_id}: only {stock} unit(s) available.")
    else:
        print("No products are below the threshold.")

    print(f"\nTOTAL INVENTORY VALUE: ₹{total_value:.2f}")
    print("=============================================")


if __name__ == "__main__":
    # Each product is stored as (product_id, price, stock_quantity).
    catalogue = [
        ("P101", 250.00, 12),
        ("P102", 499.50, 3),
        ("P103", 120.00, 0),
        ("P104", 75.00, 20),
        ("P102", 520.00, 5),       # Duplicate product ID
        ("P105", -40.00, 8),       # Invalid price
        ("P106", 150.00, -2),      # Invalid stock
        ("", 99.00, 4),            # Missing product ID
    ]

    threshold = 5
    display_report(catalogue, threshold)

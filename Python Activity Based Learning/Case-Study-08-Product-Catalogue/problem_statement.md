# Problem Statement

## Project 49: Tuple-Based Product Catalogue Audit

Store product identifiers, prices, and stock quantities in tuples; detect invalid records, calculate inventory values, and identify items requiring replenishment.

## Objectives
1. Represent each product record as a tuple containing its identifier, price, and stock quantity.
2. Detect invalid product records, including missing or duplicate identifiers, non-positive prices, and negative stock quantities.
3. Calculate the inventory value of each valid product and the total catalogue inventory value.
4. Identify products whose stock is below the specified replenishment level.
5. Display a clear audit report.

## Assumptions
- Each record has exactly three fields: product identifier, price, and stock quantity.
- Product identifiers are non-empty strings and must be unique.
- Price is a positive number.
- Stock quantity is a non-negative whole number.
- The replenishment threshold is a non-negative whole number and is applied as `stock < threshold`.
- Invalid records are reported and excluded from inventory-value calculations and replenishment checks.
- Currency is represented using the `₹` symbol; no tax or discount is applied.

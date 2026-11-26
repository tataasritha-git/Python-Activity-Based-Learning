# Test Cases

## Test Case 1: Purchase Below Discount Threshold

**Input:**

| Product | Category | Price | Quantity |
|---|---|---:|---:|
| Rice | Grocery | 100 | 2 |
| Shirt | Clothing | 500 | 1 |
| Mouse | Electronics | 1000 | 1 |

**Expected Output:**

- Subtotal: ₹1700
- Discount: ₹0
- Total Tax: ₹250
- Final Amount: ₹1950

## Test Case 2: Purchase with 5% Discount

**Input:**

| Product | Category | Price | Quantity |
|---|---|---:|---:|
| Rice | Grocery | 100 | 10 |
| Shirt | Clothing | 500 | 3 |

**Expected Output:**

- Subtotal: ₹2500
- Discount: ₹125
- Total Tax: ₹230
- Final Amount: ₹2605

## Test Case 3: Maximum Discount Limit

**Input:**

| Product | Category | Price | Quantity |
|---|---|---:|---:|
| Laptop | Electronics | 5000 | 1 |
| Rice | Grocery | 100 | 10 |

**Expected Output:**

- Subtotal: ₹6000
- Calculated discount: ₹600
- Maximum allowed discount: ₹500
- Total Tax: ₹950
- Final Amount: ₹6450

## Test Case 4: Invalid Product Category

**Input:**

Enter an unsupported product category.

**Expected Output:**

The program asks the user to enter a valid category.

## Test Case 5: Invalid Quantity

**Input:**

Enter quantity as zero or a negative number.

**Expected Output:**

The program asks the user to enter a valid quantity.
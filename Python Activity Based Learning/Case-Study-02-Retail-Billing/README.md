# Case Study 02: Retail Billing with Multiple Discount Rules

## Overview

This case study focuses on developing a Python-based retail billing system that processes multiple products, calculates product costs, applies category-specific taxes, and provides discounts based on purchase amounts.

The program generates an itemized invoice containing product details, subtotal, discount, tax, and final payable amount.

## Problem Statement

Develop a Python program to process multiple products and quantities, apply category-specific taxes, calculate threshold-based discounts, enforce maximum concession limits, and generate an itemized invoice.

## Concepts Used

- Variables and Data Types
- Arithmetic Operators
- Conditional Statements
- For Loops
- Lists
- String Operations
- Input and Output

## Tax Rules

| Product Category | Tax Rate |
|---|---:|
| Grocery | 5% |
| Clothing | 12% |
| Electronics | 18% |

## Discount Rules

| Purchase Subtotal | Discount |
|---|---:|
| ₹5000 and above | 10% |
| ₹2000 to ₹4999.99 | 5% |
| Below ₹2000 | No discount |

Maximum discount allowed: ₹500.

## Files Included

| File | Description |
|---|---|
| `problem_statement.md` | Problem description |
| `algorithm.md` | Step-by-step algorithm |
| `flowchart.png` | Program flowchart |
| `pseudocode.md` | Program logic |
| `main.py` | Python implementation |
| `test_cases.md` | Test cases |
| `outputs/` | Execution screenshots |
| `conclusion.md` | Learning outcome |

## How to Run

```bash
python main.py
```

## Expected Outcome

The program generates an itemized retail invoice with product-wise prices, category-specific taxes, applicable discounts, and the final payable amount.

## Learning Outcome

This case study helps understand how Python variables, operators, conditional statements, loops, and lists can be used to develop a practical billing application.
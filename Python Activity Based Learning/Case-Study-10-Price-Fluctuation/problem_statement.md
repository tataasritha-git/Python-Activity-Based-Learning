# Problem Statement

## Project 63: Multi-Product Price Fluctuation Analysis

Process historical product prices stored in lists, calculate percentage changes, identify maximum fluctuations, and flag products exceeding a supplied threshold.

## Objectives
1. Store the historical prices of multiple products using lists.
2. Calculate percentage price changes between consecutive observations.
3. Identify the maximum absolute percentage fluctuation for each product.
4. Identify the product with the greatest fluctuation.
5. Flag products whose maximum fluctuation exceeds a supplied threshold.

## Assumptions
- Each product has at least two historical price observations.
- Prices are numeric and non-negative.
- The number of price observations is the same for all products in one analysis.
- Percentage change between consecutive observations is calculated as `((new price - old price) / old price) × 100`.
- If the previous price is zero, percentage change is defined as 0% when the new price is also zero; otherwise it is reported as not calculable (`N/A`) because division by zero is undefined.
- Fluctuation magnitude is the absolute value of the consecutive percentage change.
- The maximum fluctuation for a product is the largest calculable absolute consecutive percentage change.
- A product is flagged only when its maximum fluctuation is strictly greater than the supplied threshold.

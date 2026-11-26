# Algorithm

1. Start.
2. Input the number of products and validate that it is a positive integer.
3. Input the number of historical price observations per product; validate that it is at least two.
4. Input the fluctuation threshold percentage and validate that it is non-negative.
5. For each product:
   - Input the product name.
   - Input the historical prices into a list.
   - Validate that every price is numeric and non-negative.
   - Compare each pair of consecutive prices.
   - If the previous price is greater than zero, calculate percentage change using `((current - previous) / previous) × 100`.
   - If both prices are zero, record 0%; if previous price is zero and current price is positive, record N/A.
   - Calculate the absolute value of each calculable percentage change.
   - Find the maximum absolute percentage fluctuation for that product.
   - Flag the product if its maximum fluctuation is greater than the threshold.
6. Compare product maximum fluctuations to identify the product with the greatest calculable fluctuation.
7. Display consecutive percentage changes, each product's maximum fluctuation, flagged products, and the greatest-fluctuation product.
8. Stop.

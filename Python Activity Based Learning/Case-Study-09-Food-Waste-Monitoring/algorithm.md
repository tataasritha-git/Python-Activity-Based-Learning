# Algorithm

1. Start.
2. Input the number of monitoring days.
3. Validate that the number of days is a positive integer.
4. Input the acceptable wastage percentage and validate that it is between 0 and 100.
5. Initialize totals for prepared meals, served meals, and leftovers.
6. Repeat for each day:
   - Input prepared meals, served meals, and leftover meals.
   - Validate that all three values are non-negative integers.
   - Ensure served meals plus leftover meals do not exceed prepared meals.
   - If prepared meals are zero, the other two values must also be zero and wastage percentage is 0.
   - Otherwise calculate wastage percentage as `(leftovers / prepared) × 100`.
   - Compare the percentage with the acceptable limit.
   - Mark the day as exceeding the limit if the percentage is greater.
   - Add the day's counts to the running totals.
7. Display the daily meal counts and wastage percentages.
8. Display all days exceeding the acceptable limit, or report that none exceeded it.
9. Display overall totals and overall wastage percentage.
10. Stop.

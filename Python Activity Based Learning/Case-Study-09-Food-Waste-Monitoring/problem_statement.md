# Problem Statement

## Project 53: Food Waste Monitoring System

Compare prepared meals, meals served, and leftovers across several days; calculate wastage percentages and identify days exceeding acceptable limits.

## Objectives
1. Collect daily counts of meals prepared, meals served, and meals left over.
2. Calculate the leftover/wastage percentage for each day.
3. Compare each day's wastage percentage with an acceptable wastage limit.
4. Identify and report days that exceed the acceptable limit.
5. Summarize total meals prepared, served, and left over across the monitoring period.

## Assumptions
- The monitoring period contains one or more days.
- Meal counts are non-negative whole numbers.
- For each day, served meals plus leftover meals cannot exceed prepared meals.
- Wastage percentage is calculated as `(leftover meals / prepared meals) × 100`.
- If zero meals are prepared, served and leftover counts must also be zero; the wastage percentage is treated as 0%.
- The acceptable wastage limit is a percentage from 0 to 100.
- A day is flagged only when its wastage percentage is strictly greater than the acceptable limit.

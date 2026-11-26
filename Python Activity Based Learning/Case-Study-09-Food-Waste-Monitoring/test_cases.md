# Test Cases

Use an acceptable wastage limit of **10%** unless stated otherwise.

| Test | Prepared | Served | Leftovers | Expected result |
|---|---:|---:|---:|---|
| 1 | 100 | 90 | 10 | 10.00%; does not exceed 10% |
| 2 | 100 | 85 | 15 | 15.00%; day is flagged |
| 3 | 80 | 80 | 0 | 0.00%; no wastage |
| 4 | 0 | 0 | 0 | 0.00%; valid zero-meal day |
| 5 | 50 | 40 | 10 | 20.00%; day is flagged |
| 6 | 60 | 50 | 15 | Rejected; served + leftovers exceed prepared |
| 7 | -10 | 0 | 0 | Rejected; meal counts cannot be negative |
| 8 | 40 | 35 | 5 | 12.50%; day is flagged |

## Sample multi-day data
Acceptable wastage limit: 10%

| Day | Prepared | Served | Leftovers | Wastage |
|---|---:|---:|---:|---:|
| 1 | 100 | 90 | 10 | 10.00% |
| 2 | 120 | 100 | 20 | 16.67% |
| 3 | 80 | 80 | 0 | 0.00% |
| 4 | 150 | 125 | 25 | 16.67% |

Expected summary:
- Total prepared: 450 meals
- Total served: 395 meals
- Total leftovers: 55 meals
- Overall wastage: 12.22%
- Days exceeding the limit: 2 and 4
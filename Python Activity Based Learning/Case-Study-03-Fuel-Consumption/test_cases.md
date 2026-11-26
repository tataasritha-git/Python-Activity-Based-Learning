# Test Cases

## Test Case 1: Comparing Three Vehicles

**Input:**

- Journey distance: 300 km
- Reserve percentage: 10%

| Vehicle | Mileage | Fuel Price | Tank Capacity |
|---|---:|---:|---:|
| Car A | 15 km/l | ₹100 | 25 L |
| Car B | 20 km/l | ₹105 | 20 L |
| Car C | 12 km/l | ₹98 | 25 L |

**Expected Output:**

| Vehicle | Total Fuel Required | Status | Journey Cost |
|---|---:|---|---:|
| Car A | 22 L | Feasible | ₹2200 |
| Car B | 16.5 L | Feasible | ₹1732.50 |
| Car C | 27.5 L | Not Feasible | — |

**Lowest-cost feasible vehicle:** Car B

## Test Case 2: Different Journey Distance

**Input:**

- Journey distance: 200 km
- Reserve percentage: 10%

| Vehicle | Mileage | Fuel Price | Tank Capacity |
|---|---:|---:|---:|
| Bike A | 40 km/l | ₹105 | 10 L |
| Bike B | 50 km/l | ₹100 | 10 L |

**Expected Output:**

- Bike A fuel requirement including reserve: 5.5 L
- Bike A journey cost: ₹577.50
- Bike B fuel requirement including reserve: 4.4 L
- Bike B journey cost: ₹440

**Lowest-cost feasible vehicle:** Bike B

## Test Case 3: No Feasible Vehicle

**Input:**

- Journey distance: 300 km
- Reserve percentage: 10%

| Vehicle | Mileage | Fuel Price | Tank Capacity |
|---|---:|---:|---:|
| Car A | 15 km/l | ₹100 | 10 L |
| Car B | 20 km/l | ₹105 | 10 L |

**Expected Output:**

```text
No feasible vehicle found for this journey.
```

## Test Case 4: Invalid Mileage

**Input:**

Enter mileage as zero or a negative number.

**Expected Output:**

```text
Mileage must be greater than zero.
```

## Test Case 5: Invalid Journey Distance

**Input:**

Enter zero or a negative journey distance.

**Expected Output:**

```text
Distance must be greater than zero.
```
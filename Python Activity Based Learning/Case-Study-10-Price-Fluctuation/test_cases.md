# Test Cases

The threshold is **10%** unless otherwise specified.

| Test | Historical prices | Expected consecutive changes | Expected maximum fluctuation |
|---|---|---|---:|
| 1 | `[100, 110, 105]` | `+10.00%`, `-4.55%` | 10.00%; not flagged at a 10% threshold |
| 2 | `[200, 180, 225]` | `-10.00%`, `+25.00%` | 25.00%; flagged |
| 3 | `[50, 50, 50]` | `0.00%`, `0.00%` | 0.00%; not flagged |
| 4 | `[0, 0, 10]` | `0.00%`, `N/A` | 0.00% calculable maximum; N/A transition is skipped |
| 5 | `[0, 20, 25]` | `N/A`, `+25.00%` | 25.00%; flagged |
| 6 | `[100, 90]` | `-10.00%` | 10.00%; not flagged at exactly 10% |
| 7 | Negative price | Input rejected; user must re-enter a non-negative price | No result until valid input |

## Sample multi-product data

Threshold: 10%

| Product | Historical prices | Consecutive changes | Maximum fluctuation | Status |
|---|---|---|---:|---|
| Rice | `[50, 55, 54]` | `+10.00%`, `-1.82%` | 10.00% | Within threshold |
| Milk | `[60, 66, 72]` | `+10.00%`, `+9.09%` | 10.00% | Within threshold |
| Oil | `[150, 135, 165]` | `-10.00%`, `+22.22%` | 22.22% | Flagged |
| Sugar | `[45, 45, 45]` | `0.00%`, `0.00%` | 0.00% | Within threshold |

Expected greatest fluctuation: Oil, at 22.22%.
Expected flagged product: Oil.

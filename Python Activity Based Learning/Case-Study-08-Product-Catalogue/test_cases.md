# Test Cases

The following cases use a replenishment threshold of **5 units**.

| Test | Input / condition | Expected result |
|---|---|---|
| 1 | Valid tuple `("P101", 250.0, 12)` | Accepted; inventory value ₹3000.00 |
| 2 | Stock is below threshold: `("P102", 499.5, 3)` | Accepted and flagged for replenishment |
| 3 | Stock is zero: `("P103", 120.0, 0)` | Accepted and flagged for replenishment; value ₹0.00 |
| 4 | Duplicate ID `P102` | Rejected as duplicate |
| 5 | Negative price `("P105", -40.0, 8)` | Rejected as invalid price |
| 6 | Negative stock `("P106", 150.0, -2)` | Rejected as invalid stock |
| 7 | Empty product ID `("", 99.0, 4)` | Rejected as invalid ID |
| 8 | Valid record with stock equal to threshold | Accepted; not flagged because rule is `stock < threshold` |
| 9 | Malformed record with two or four fields | Rejected because a tuple must contain exactly three fields |

## Sample catalogue result
- Valid products: P101, P102, P103, P104
- Invalid records: duplicate P102, negative price, negative stock, empty ID
- Replenishment items: P102 and P103
- Total inventory value: ₹5,998.50

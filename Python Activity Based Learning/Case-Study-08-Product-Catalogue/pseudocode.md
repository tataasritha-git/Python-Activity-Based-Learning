# Pseudocode

```text
BEGIN
    catalogue ← list of product tuples
    threshold ← minimum stock level
    seen_ids ← empty list
    valid_products ← empty list
    invalid_records ← empty list
    replenishment_list ← empty list
    total_value ← 0

    FOR each record IN catalogue
        IF record does not contain exactly 3 fields
            add record and reason to invalid_records
            CONTINUE
        END IF

        UNPACK record INTO product_id, price, stock

        IF product_id is not a non-empty string
            add invalid reason
        ELSE IF product_id is already in seen_ids
            add invalid reason
        ELSE IF price is not numeric OR price <= 0
            add invalid reason
        ELSE IF stock is not an integer OR stock < 0
            add invalid reason
        END IF

        IF record has an invalid reason
            add record and reason to invalid_records
        ELSE
            add product_id to seen_ids
            add record to valid_products
            item_value ← price * stock
            total_value ← total_value + item_value

            IF stock < threshold
                add record to replenishment_list
            END IF
        END IF
    END FOR

    DISPLAY valid product report
    DISPLAY invalid record report
    DISPLAY replenishment report
    DISPLAY total_value
END
```

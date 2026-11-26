# Pseudocode

```text
BEGIN
    INPUT product_count
    VALIDATE product_count > 0

    INPUT observation_count
    VALIDATE observation_count >= 2

    INPUT threshold
    VALIDATE threshold >= 0

    products ← empty list
    FOR each product
        INPUT product_name
        prices ← empty list

        REPEAT observation_count times
            INPUT price
            VALIDATE price >= 0
            APPEND price TO prices
        END REPEAT

        changes ← empty list
        magnitudes ← empty list

        FOR index FROM 1 TO observation_count - 1
            previous ← prices[index - 1]
            current ← prices[index]

            IF previous > 0
                change ← ((current - previous) / previous) * 100
                APPEND change TO changes
                APPEND ABS(change) TO magnitudes
            ELSE IF current = 0
                APPEND 0 TO changes
                APPEND 0 TO magnitudes
            ELSE
                APPEND N/A TO changes
            END IF
        END FOR

        IF magnitudes is not empty
            maximum ← MAX(magnitudes)
        ELSE
            maximum ← N/A
        END IF

        STORE product name, prices, changes, maximum
    END FOR

    FIND product with greatest calculable maximum
    DISPLAY each product's changes and maximum fluctuation
    DISPLAY products whose maximum > threshold
    DISPLAY greatest-fluctuation product
END
```

# Pseudocode

```text
BEGIN
    INPUT number_of_days
    WHILE number_of_days is not a positive integer
        DISPLAY error
        INPUT number_of_days
    END WHILE

    INPUT acceptable_limit
    WHILE acceptable_limit < 0 OR acceptable_limit > 100
        DISPLAY error
        INPUT acceptable_limit
    END WHILE

    total_prepared ← 0
    total_served ← 0
    total_leftovers ← 0
    daily_records ← empty list
    exceeded_days ← empty list

    FOR day FROM 1 TO number_of_days
        INPUT prepared, served, leftovers

        VALIDATE counts are non-negative integers
        VALIDATE served + leftovers <= prepared
        IF prepared = 0 THEN
            wastage_percentage ← 0
        ELSE
            wastage_percentage ← leftovers / prepared * 100
        END IF

        IF wastage_percentage > acceptable_limit
            ADD day to exceeded_days
        END IF

        ADD daily values and percentage to daily_records
        UPDATE total_prepared, total_served, total_leftovers
    END FOR

    DISPLAY daily_records
    DISPLAY exceeded_days or no-exceedance message

    IF total_prepared = 0
        overall_percentage ← 0
    ELSE
        overall_percentage ← total_leftovers / total_prepared * 100
    END IF

    DISPLAY totals and overall_percentage
END
```

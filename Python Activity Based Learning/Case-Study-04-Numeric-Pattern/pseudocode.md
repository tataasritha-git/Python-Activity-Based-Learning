# Pseudocode

```text
START

INPUT size

IF size is not a positive integer:
    DISPLAY "Invalid dimension"
    STOP
END IF

total_rows = (2 * size) - 1

FOR row = 1 TO total_rows:

    IF row <= size:
        level = row
    ELSE:
        level = total_rows - row + 1
    END IF

    leading_spaces = size - level

    IF level = 1:

        DISPLAY leading_spaces + level

    ELSE:

        inner_spaces = (2 * level) - 3

        DISPLAY leading_spaces
                + level
                + inner_spaces
                + level

    END IF

END FOR

STOP
```
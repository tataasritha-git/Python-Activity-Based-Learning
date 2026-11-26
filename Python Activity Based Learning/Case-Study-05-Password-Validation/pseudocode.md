# Pseudocode

```text
START

INPUT password

SET has_upper = FALSE
SET has_lower = FALSE
SET has_digit = FALSE
SET has_special = FALSE
SET repeated_run = FALSE
SET failed_rules = empty list

FOR each character ch in password
    IF ch is between 'A' and 'Z'
        SET has_upper = TRUE
    ELSE IF ch is between 'a' and 'z'
        SET has_lower = TRUE
    ELSE IF ch is between '0' and '9'
        SET has_digit = TRUE
    ELSE
        SET has_special = TRUE
    END IF
END FOR

IF length(password) < 8
    ADD "Minimum length..." to failed_rules
END IF
IF has_upper is FALSE
    ADD "Uppercase..." to failed_rules
END IF
IF has_lower is FALSE
    ADD "Lowercase..." to failed_rules
END IF
IF has_digit is FALSE
    ADD "Digit..." to failed_rules
END IF
IF has_special is FALSE
    ADD "Special character..." to failed_rules
END IF

SET count = 1
FOR i from 1 to length(password) - 1
    IF password[i] = password[i - 1]
        count = count + 1
        IF count >= 3
            SET repeated_run = TRUE
        END IF
    ELSE
        SET count = 1
    END IF
END FOR
IF repeated_run is TRUE
    ADD "No three identical consecutive characters..." to failed_rules
END IF

SET lower_password = lowercase(password)
FOR each word in ["password", "admin", "1234"]
    IF word occurs in lower_password
        ADD "Prohibited substring..." to failed_rules
    END IF
END FOR

DISPLAY each rule result
IF failed_rules is empty
    DISPLAY "Password is VALID"
ELSE
    DISPLAY "Password is INVALID" and failed_rules
END IF

STOP
```

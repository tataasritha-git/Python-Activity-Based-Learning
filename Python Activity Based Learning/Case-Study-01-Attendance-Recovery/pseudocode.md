# Pseudocode

```text
START

INPUT total_classes
INPUT attended_classes
INPUT required_percentage

IF total_classes <= 0 OR
   attended_classes < 0 OR
   attended_classes > total_classes
   DISPLAY "Invalid input"
   STOP
END IF

current_percentage =
    (attended_classes / total_classes) * 100

DISPLAY current_percentage

additional_classes = 0

WHILE ((attended_classes + additional_classes)
       / (total_classes + additional_classes)) * 100
       < required_percentage

    additional_classes = additional_classes + 1

END WHILE

DISPLAY additional_classes

STOP
```
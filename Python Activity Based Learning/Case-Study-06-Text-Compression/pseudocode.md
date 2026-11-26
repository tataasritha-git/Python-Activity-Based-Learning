START

INPUT text

INITIALIZE runs as empty list

IF text is not empty THEN

    SET current_character = first character
    SET count = 1

    FOR i from 1 to length(text) - 1

        IF text[i] = current_character THEN
            count = count + 1

        ELSE
            APPEND (current_character, count) to runs

            SET current_character = text[i]
            SET count = 1

        END IF

    END FOR

    APPEND (current_character, count) to runs

END IF

INITIALIZE encoded_parts as empty list

FOR each (character, count) in runs

    CREATE encoded group using character and count
    APPEND encoded group to encoded_parts

END FOR

JOIN encoded_parts to generate encoded_text

SET original_length = length(text)
SET encoded_length = length(encoded_text)

DISPLAY original text
DISPLAY encoded text
DISPLAY original length
DISPLAY encoded length

IF encoded_length < original_length THEN

    DISPLAY "Compression is beneficial"

ELSE

    DISPLAY "Compression is not beneficial"

END IF

STOP

# Case Study 06: Text Compression Using Character Runs

text = input("Enter a string: ")

runs = []

# Step 1: Group consecutive repeated characters

if text != "":

    current_character = text[0]
    count = 1

    for i in range(1, len(text)):

        if text[i] == current_character:
            count = count + 1

        else:
            runs.append((current_character, count))

            current_character = text[i]
            count = 1

    # Store the final character group
    runs.append((current_character, count))


# Step 2: Generate encoded representation

encoded_parts = []

for character, count in runs:

    encoded_group = repr(character) + "(" + str(count) + ")"
    encoded_parts.append(encoded_group)

encoded_text = " | ".join(encoded_parts)


# Step 3: Calculate lengths

original_length = len(text)
encoded_length = len(encoded_text)


# Step 4: Display results

print("\n========== TEXT COMPRESSION REPORT ==========")

print("Original Text:", text)

if encoded_text == "":
    print("Encoded Text: (empty)")
else:
    print("Encoded Text:", encoded_text)

print("Original Length:", original_length)
print("Encoded Length:", encoded_length)

# Step 5: Compare lengths

if encoded_length < original_length:

    print("\nCompression is BENEFICIAL")

else:

    print("\nCompression is NOT BENEFICIAL")

print("============================================")

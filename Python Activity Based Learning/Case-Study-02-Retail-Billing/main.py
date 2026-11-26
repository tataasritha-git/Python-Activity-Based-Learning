
print("========== RETAIL BILLING SYSTEM ==========")

number_of_products = int(input("Enter number of products: "))

while number_of_products <= 0:
    print("Please enter a valid number of products.")
    number_of_products = int(input("Enter number of products: "))

products = []

subtotal = 0
total_tax = 0

for i in range(number_of_products):

    print("\nProduct", i + 1)

    name = input("Enter product name: ")

    category = input(
        "Enter category (Grocery/Clothing/Electronics): "
    ).lower()

    while category not in ["grocery", "clothing", "electronics"]:
        print("Invalid category. Try again.")
        category = input(
            "Enter category (Grocery/Clothing/Electronics): "
        ).lower()

    price = float(input("Enter unit price: "))

    while price < 0:
        print("Price cannot be negative.")
        price = float(input("Enter unit price: "))

    quantity = int(input("Enter quantity: "))

    while quantity <= 0:
        print("Quantity must be greater than zero.")
        quantity = int(input("Enter quantity: "))

    amount = price * quantity

    if category == "grocery":
        tax_rate = 5

    elif category == "clothing":
        tax_rate = 12

    else:
        tax_rate = 18

    tax = amount * tax_rate / 100

    subtotal += amount
    total_tax += tax

    products.append(
        (name, category, price, quantity, amount, tax)
    )

# Calculate discount

if subtotal >= 5000:
    discount = subtotal * 10 / 100

elif subtotal >= 2000:
    discount = subtotal * 5 / 100

else:
    discount = 0

# Apply maximum discount limit

if discount > 500:
    discount = 500

# Calculate final amount

final_amount = subtotal + total_tax - discount

# Display invoice

print("\n========== ITEMIZED INVOICE ==========")

print("Product       Category       Amount       Tax")

for product in products:

    name, category, price, quantity, amount, tax = product

    print(
        name, "   ",
        category, "   ",
        amount, "   ",
        round(tax, 2)
    )

print("--------------------------------------")

print("Subtotal       :", round(subtotal, 2))
print("Discount       :", round(discount, 2))
print("Total Tax      :", round(total_tax, 2))
print("--------------------------------------")

print("FINAL AMOUNT   :", round(final_amount, 2))

print("======================================")

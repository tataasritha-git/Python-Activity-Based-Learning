# Pseudocode

```text
START

INPUT number_of_products

subtotal = 0
total_tax = 0
products = EMPTY LIST

FOR each product:

    INPUT product_name
    INPUT category
    INPUT unit_price
    INPUT quantity

    VALIDATE product details

    product_amount = unit_price * quantity

    IF category = "Grocery":
        tax_rate = 5
    ELSE IF category = "Clothing":
        tax_rate = 12
    ELSE IF category = "Electronics":
        tax_rate = 18
    ELSE:
        DISPLAY "Invalid category"

    product_tax = product_amount * tax_rate / 100

    subtotal = subtotal + product_amount
    total_tax = total_tax + product_tax

    STORE product details in products

END FOR

IF subtotal >= 5000:
    discount = subtotal * 10 / 100
ELSE IF subtotal >= 2000:
    discount = subtotal * 5 / 100
ELSE:
    discount = 0

IF discount > 500:
    discount = 500

final_amount = subtotal + total_tax - discount

DISPLAY itemized invoice
DISPLAY subtotal
DISPLAY discount
DISPLAY total_tax
DISPLAY final_amount

STOP
```
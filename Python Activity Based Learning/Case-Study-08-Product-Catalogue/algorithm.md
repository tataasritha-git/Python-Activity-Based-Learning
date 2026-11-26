# Algorithm

1. Start.
2. Define the product catalogue as a list of tuples. Each tuple stores product ID, price, and stock quantity.
3. Read or define the minimum stock threshold.
4. Initialize a list of seen product IDs, an inventory total, and lists for valid and invalid records.
5. For each product tuple:
   - Check that it contains exactly three fields.
   - Check that the product ID is a non-empty string and has not appeared before.
   - Check that the price is numeric and greater than zero.
   - Check that stock is an integer and is not negative.
   - If any check fails, record the reason and mark the record invalid.
   - Otherwise, add the record to valid products, calculate `price × stock`, and add it to the total inventory value.
   - If stock is below the threshold, add the product to the replenishment list.
6. Display valid products and their individual inventory values.
7. Display invalid records with reasons.
8. Display products requiring replenishment.
9. Display total inventory value.
10. Stop.

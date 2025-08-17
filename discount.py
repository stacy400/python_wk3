#Define the function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

# Use the function to compute the result
final_price = calculate_discount(price, discount_percent)

# Display the result
if discount_percent >= 20:
    print(f"Discount applied! Final price: {final_price}")
else:
    print(f"No discount applied. Price remains: {final_price}")

price = "1250.50"
qty = "3"


price = float(price)
qty = int(qty)


subtotal = price * qty

total = subtotal + (subtotal * 0.10)

# Print results
print("Subtotal", subtotal)
print("Total", round(total, 2))
print("Rounded", round(total))
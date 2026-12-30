#Item stored in tuples inside a list.
cart = [("Laptop", 55000, 1), ("Mouse", 800, 2), ("USB Cable", 300, 3)]

# Create variabLes to assign each element  in the price and then give them 0.

item = 0
price = 0
quantity = 0
grant_total = 0
for item, price, quantity  in cart:
    grant_total += price*quantity

print("Your grant total is ", grant_total)


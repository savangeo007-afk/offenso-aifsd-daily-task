#Item stored in tuples inside a list.
cart = [("Laptop", 55000, 1), ("Mouse", 800, 2), ("USB Cable", 300, 3)]

# Create variabLes to assign each element  in the price and then give them 0.

item = 0
price = 0
quantity = 0
grant_total = 0
for item, price, quantity  in cart: # Loop through each tuple in the cart list and then take them out of the list individually one at a time.
    grant_total += price*quantity # Assign total price and then calculate the total price, first calculate price*quantity of each and then later add one by one to get the final amount

print("Your grant total is ", grant_total)# Print the value as it is .


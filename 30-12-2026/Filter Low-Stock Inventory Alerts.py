#A warehouse system tracks stock as (sku, quantity) tuples. Generate a list of SKUs that need restocking (quantity less than 10).
#[('SKU-02', 5), ('SKU-03', 0)]

inventory = [("SKU-01", 45), ("SKU-02", 5), ("SKU-03", 0), ("SKU-04", 12)]

for serial_number, quantity in inventory:
    if quantity < 10:
        
        print([serial_number],(quantity))

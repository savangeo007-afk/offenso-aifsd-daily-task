# User input required : Customer name, Age, product name, product price, prequired quantity.
# Stock availablity = 10.

# user details

userName = (input(f"What is your name? \n Enter your Name : "))

Age = int(input(f" How old are you ? \n What is your age : "))


# check customer eligiblity 
if Age >= 18:
    is_member = (input(f" Do you own an active member ship  True/False: ")) == "True"
    print(is_member)
    
    product_name = (input(f" Enter the name of your product : "))
    product_price = (float(input(" Enter the price of your product : ")))
    required_quantity = int(input("Enter your quantity : " ))
else: 
    print(" User must be atleast 18 years of age")
    exit()

quantity = 10
if required_quantity > 0:
    total_price = float(product_price * required_quantity) #calculate total price
    discount = 0
    
    if total_price >= 10000:
        discount = 0.20
    elif total_price >= 5000:
        discount = 0.10
    elif total_price >= 2000:
        discount = 0.05
    else: discount = 0

    additional_discount = 0

    if is_member == True:
        additional_discount = 0.05
    else: 
        additional_discount = 0 

else: 
    (" Enter a vaid quantity")
    required_quantity = int(input("Enter your quantity : " ))


if required_quantity > 10:
    print(" The asked quantity is not available, The total quantity of", product_name, " available is ", quantity, "Please enter a valid quantity")


delivery_charge = 0

if total_price >=10000:
    delivery_charge = 0
else: 
    delivery_charge =  50

grand_total = ()

discount_price =  float(total_price * discount)
discounted_amount = float(total_price - discount_price)


if additional_discount == 0.05:
     membership_special_price_true = float(discounted_amount * additional_discount) 
     total_grand_price = float( discounted_amount - membership_special_price_true)

total_price_before_delivery_charge = total_grand_price or discounted_amount

grand_total = float(total_price_before_delivery_charge + delivery_charge)


print(" Your grand total is ", float(grand_total))
print(type(grand_total))
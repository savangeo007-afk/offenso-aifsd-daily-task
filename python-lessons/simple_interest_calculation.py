# To calculate principle amount, rate of interest, time with this calculate simple interest. Formula is P * R * T /100

p = float(input("enter the principle amount : " ))
q = float(input("enter the Rate of interest : "))
t = int(input(" Enter the time : "))
simple_interest =  float (p * q * t / 100)
print("interest on", p, " is ", simple_interest)
total_amount = float(simple_interest + p)

print("Total amount you need to pay in the time period of ", t, " Month/year/quarter is ", total_amount)
print(simple_interest , " This is the amount that you need to pay as interest of", p, "in the time period of ", int(t) , " Month/ Quater/ Year")



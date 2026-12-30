number = int(input("Enter a number : "))
if number > 0:
    print("positive")

elif number < 0 :
    print("Negative")

else:
    print("the number is 0")

# expected output
# positive odd
#positive even
#negative odd
#negative even
# the number is zero.

if number > 0 and number % 2 == 0 :
    if number % 2 == 0 :
        print("The number", number, " is a postive even number")
else:
    print("you have entered a negative odd number")

if number < 0 and number % 2 == 1 :
        print("this is a negative even number")
else :
        print("negative odd number")
 
  
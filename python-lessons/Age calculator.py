# Get the DOB of the user and calculate their age : Formula is current year - the DOB year

current_year = 2026
user_age = int(input("Enter your DOB year: " ))
user_age_in_10_years = (user_age + 10)
age = current_year - user_age



print(" You are currently",int(age), " years Old")
print("You will be", age + 10, "years old in", current_year + 10)
print("You will be", age + 20, " years old in ", current_year + 20)

## cre
age_of_mother = int(input("enter the current age of your mother : "))
print(" You are ", age, " and your mother is ", age_of_mother, " year old " )
age_of_mother_when_user_born = int( age_of_mother - age)
print(" So your mother was", age_of_mother_when_user_born, "years old when you were born")


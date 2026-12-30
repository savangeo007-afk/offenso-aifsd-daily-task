#Create a Square List

#Create a new list containing the square of each element.

#python
#numbers = [1, 2, 3, 4, 5]


numbers = [1, 2, 3, 4, 5]

square = [num**2 for num in numbers]
print(list(square))
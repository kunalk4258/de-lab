# Use a list comprehension for the squares of the even numbers from 1 to 20.


even_square = [x**2 for x in range(1,21) if x % 2 ==0]

print(even_square)
"""
*3.2 (Game: square of a number) The program in Listing 3.1 generates two integers and prompts the user
to enter the sum of these two integers. Revise the program to generate one single digit integer and
prompt the user to enter the square of the integer.

What is square of 4? 16
Square of 4 = 16 is True

What is square of 6? 23
Square of 6 = 23 is False
"""

import random

# Generate random numbers
number = random.randint(0, 9)

# Prompt the user to enter and answer
answer = int(input("What is square of " + str(number) + "? "))

# Display result
print("Square of", number, "=", answer, "is", (number * number == answer))

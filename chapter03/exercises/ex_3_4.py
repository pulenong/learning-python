"""
**3.4 (Game: multiply two numbers)
The program in Listing 3.1 generates two integers and prompts the user to enter the sum of these
two integers. Revise the program to generate two-digit nonzero integers and prompt the user to
enter the product of these two integers

What is 18 * 6? 108
18 * 6 = 100 is True
"""

import random

# Generate random nonzero numbers - 10 to 99
number1 = random.randrange(10, 100) # alternatively random.randint(10, 99)
number2 = random.randrange(10, 100) # alternatively random.randint(10, 99)

# Prompt the user to enter an answer
answer = int(input("What is " + str(number1) + " * " + str(number2) + "? "))

# Display result
print(number1, "*", number2, "=", answer, "is", (number1 * number2 == answer))
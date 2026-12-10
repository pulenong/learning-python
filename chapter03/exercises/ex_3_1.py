"""
(Algebra: solve quadratic equations) The two roots of a quadratic equation,
for example ax^2 + bx + c = 0 can be obtained using the following formula:

r1 = (-b + sqrt(b^2 - 4ac) / 2a) and r2 = (-b - sqrt(b^2 - 4ac) / 2a)

b^2 - 4ac is called the discriminant of the quadratic equation. 
If it is positive, the equation has two real roots. If it is zero, the equation has one root. 
If it is negative, the equation has no real roots.
Write a program that prompts the user to enter values for a, b, and c and displays the result based on the discriminant.
If the discriminant is positive, display two roots. 
If the discriminant is 0, display one root.
Otherwise, display “The equation has no real roots”.

Enter a: 13.5
Enter b: 45.2
Enter c: 12.4
The roots are -0.3014832803673518 and -3.046664867780797
"""

import math

# Prompt the user for input
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

# Compute the discriminant
discriminant = b * b - 4 * a * c

# Display the result based on the discriminant
if discriminant > 0:
    r1 = (-b + math.sqrt(discriminant)) / (2 * a)
    r2 = (-b - math.sqrt(discriminant)) / (2 * a)
    print("The roots are", r1, "and", r2)
elif discriminant == 0:
    r = -b / (2 * a)
    print("The equation has one root:", r)
else:
    print("The equation has no real roots")

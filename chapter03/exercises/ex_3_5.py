"""
*3.5 (Find future month) Write a program that prompts the user to enter an integer
for the current month(January is 0, February is 1, ..., and December is 11). Also
prompt the user to enter the number of months elapsed from the current month and
display the future month of the year.

Enter current month: 4
Enter the number of months elapsed since current month: 6
Current month is May and the future month is November
"""

# Prompt the user for input
currentMonth = int(input("Enter current month: "))
monthsElapsed = int(input("Enter the number of months elapsed since current month: "))

# Compute future month
futureMonth = (currentMonth + monthsElapsed) % 12

# Assign currentMonth a string value
match currentMonth:
    case 0:
        currentMonthName = "January"
    case 1:
        currentMonthName = "February"
    case 2:
        currentMonthName = "March"
    case 3:
        currentMonthName = "April"
    case 4:
        currentMonthName = "May"
    case 5:
        currentMonthName = "June"
    case 6:
        currentMonthName = "July"
    case 7:
        currentMonthName = "August"
    case 8:
        currentMonthName = "September"
    case 9:
        currentMonthName = "October"
    case 10:
        currentMonthName = "November"
    case 11:
        currentMonthName = "December"

# Assign futureMonth a string value
match futureMonth:
    case 0: futureMonthName = "January"
    case 1: futureMonthName = "February"
    case 2: futureMonthName = "March"
    case 3: futureMonthName = "April"
    case 4: futureMonthName = "May"
    case 5: futureMonthName = "June"
    case 6: futureMonthName = "July"
    case 7: futureMonthName = "August"
    case 8: futureMonthName = "September"
    case 9: futureMonthName = "October"
    case 10: futureMonthName = "November"
    case 11: futureMonthName = "December"

# Display result
print("Current month is", currentMonthName, "and the future month is", futureMonthName)
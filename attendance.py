print("Welcome to the attendance calculator")
dayPresent = int(input("Enter how many days you were present: "))
dayAbsent = int(input("Enter how many days were you absent: "))

# Calculate the initial attendance percentage
initialTotalDays = dayPresent + dayAbsent
result = int((dayPresent / initialTotalDays) * 100)

print(f"Your attendance is {result}%")

if result < 80:
    extraDays = 0
    # Create copies of the variables to simulate future attendance
    currentPresent = dayPresent
    currentTotal = initialTotalDays
    
    # Loop until the percentage is 80% or more
    while (currentPresent / currentTotal) * 100 < 80:
        extraDays += 1        # Increment the counter for additional days
        currentPresent += 1   # Increase the total days present
        currentTotal += 1     # Increase the overall total days (since the new days are added)

    print("-" * 30)
    print(f"To reach 80% attendance, you need to be present for {extraDays} more consecutive days.")
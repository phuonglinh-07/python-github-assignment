#welcome message
print("Welcome to my Python program!")
#ask for input
hours = input("How many hours did you study today? ")
#convert input and calculate
hours = float(hours)
weekly_hours = hours * 7
#display result
print(f"You are on track to study {weekly_hours} hours this week.")
#error handling
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
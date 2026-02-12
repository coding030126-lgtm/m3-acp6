import calendar #inbuilt calendar module

# Year and month we want to show
year = int(input("Enter the year (YYYY): "))
month = int(input("Enter the month (1-12): "))   # 11 means November

# Print the calendar for that month
print(calendar.month(year, month))

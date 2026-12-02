from datetime import datetime, date, timedelta

# 1. Print today's date and current time
current_datetime = datetime.now()
today_date = date.today()

print("Current date and time:", current_datetime)
print("Today's date:", today_date)

# 2. Create a fixed date and print its weekday
fixed_date = date(2001, 10, 10)

print("\nFixed date:", fixed_date)
print("Weekday:", fixed_date.strftime("%A"))

# 3. Take date of birth and calculate age
date_of_birth_input = input("\nEnter your date of birth (YYYY-MM-DD): ")

date_of_birth = datetime.strptime(date_of_birth_input, "%Y-%m-%d").date()

today = date.today()

age = today.year - date_of_birth.year

if (today.month, today.day) < (date_of_birth.month, date_of_birth.day):
    age -= 1

print("Your age is:", age, "years")


# 4. Calculate days left for a target date
target_date_input = input("\nEnter a target date (YYYY-MM-DD): ")

target_date = datetime.strptime(target_date_input, "%Y-%m-%d").date()

days_left = (target_date - today).days

print("Days left for target date:", days_left)

# 5. Format today's date in three styles
print("\nDate Formats:")

print("DD/MM/YYYY:", today.strftime("%d/%m/%Y"))
print("Full month format:", today.strftime("%d %B %Y"))
print("YYYY-MM-DD:", today.strftime("%Y-%m-%d"))

# 6. Calculate dates using timedelta
date_after_30_days = today + timedelta(days=30)
date_before_15_days = today - timedelta(days=15)

print("\nDate after 30 days:", date_after_30_days)
print("Date 15 days before:", date_before_15_days)

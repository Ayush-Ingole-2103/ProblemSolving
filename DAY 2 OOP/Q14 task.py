day = input("Enter day name: ").lower()
weekends = {"saturday", "sunday"}
weekdays = {"monday", "tuesday", "wednesday", "thursday", "friday"}

if day in weekends:
    print("Weekend")
elif day in weekdays:
    print("Working day")
else:
    print("Invalid day name")
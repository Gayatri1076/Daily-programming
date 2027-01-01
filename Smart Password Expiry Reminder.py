from datetime import datetime, timedelta

print("===== Password Expiry Reminder =====")

username = input("Enter username: ")
created_date = input("Enter password creation date (DD-MM-YYYY): ")
valid_days = int(input("Enter password validity in days: "))

try:
    created = datetime.strptime(created_date, "%d-%m-%Y")
    expiry = created + timedelta(days=valid_days)
    today = datetime.today()

    print("\n===== Password Report =====")
    print("Username:", username)
    print("Created Date:", created.strftime("%d-%m-%Y"))
    print("Expiry Date:", expiry.strftime("%d-%m-%Y"))

    remaining = (expiry.date() - today.date()).days

    if remaining > 0:
        print("Days Remaining:", remaining)
        print("Status: Password is Active")
    elif remaining == 0:
        print("Status: Password Expires Today!")
    else:
        print("Status: Password Expired!")

except ValueError:
    print("Invalid date format! Use DD-MM-YYYY.")
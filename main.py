from datetime import datetime

print("Welcome to PlaceTrack v0.0.5")

applications = []

valid_statuses = [
    "Applied",
    "Interviewing",
    "Offered",
    "Rejected",
    "Withdrawn",
]

while True:
    print("""
    ========== MAIN MENU ==========
    1. Add Application
    2. View All Applications
    3. Exit
    ===============================
    """)

    choice = input("Enter your choice number: ").strip()

    if choice == "1":
        # Validate application count
        while True:
            try:
                count = int(input("Enter count: "))
                if count <= 0:
                    print("Count must be greater than zero.")
                else:
                    break
            except ValueError:
                print("Enter a valid integer.")

        for i in range(count):
            application = {}
            print(f"\nEnter details for Application {i + 1}")

            # Validate company name
            while True:
                company_name = input("Enter Company Name: ").strip()
                if not company_name:
                    print("Company name cannot be empty.")
                else:
                    application["company_name"] = company_name
                    break

            # Validate role
            while True:
                role = input("Enter Your Role: ").strip()
                if not role:
                    print("Role cannot be empty.")
                else:
                    application["role"] = role
                    break

            # Validate location
            while True:
                location = input("Enter Location: ").strip()
                if not location:
                    print("Location cannot be empty.")
                else:
                    application["location"] = location
                    break

            # Validate date
            while True:
                date = input("Enter Date (DD-MM-YYYY): ").strip()
                try:
                    parsed_date = datetime.strptime(date, "%d-%m-%Y")
                    formatted_date = (
                        f"{parsed_date.day:02d}-"
                        f"{parsed_date.month:02d}-"
                        f"{parsed_date.year:04d}"
                    )
                    if date != formatted_date:
                        print("Date must be in DD-MM-YYYY format.")
                        continue
                    application["date"] = formatted_date
                    break
                except ValueError:
                    print("Invalid date. Enter a valid DD-MM-YYYY date.")

            # Validate and normalize status
            print("\nAllowed statuses:", ", ".join(valid_statuses))

            while True:
                status = input("Enter Status: ").strip().capitalize()
                if not status:
                    print("Status cannot be empty.")
                elif status not in valid_statuses:
                    print("Invalid status.")
                    print("Allowed statuses:", ", ".join(valid_statuses))
                else:
                    application["status"] = status
                    break

            # Store only completely validated applications
            applications.append(application)

            print(f"Application {i + 1} added successfully.")

        print("\nAll applications added successfully.")

    elif choice == "2":
        if not applications:
            print("No applications found.")
            continue

        print("\n======= APPLICATION DETAILS =======")

        for i, application in enumerate(applications, start=1):
            print(f"\nApplication {i}")
            print("-----------------------------------")
            print(f"Company  : {application['company_name']}")
            print(f"Role     : {application['role']}")
            print(f"Location : {application['location']}")
            print(f"Date     : {application['date']}")
            print(f"Status   : {application['status']}")

        print(f"\nTotal applications: {len(applications)}")

    elif choice == "3":

        print("Thank you for using PlaceTrack!")
        break

    else:
        print("Invalid choice. Please try again.")

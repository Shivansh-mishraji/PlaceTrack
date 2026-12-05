print("Welcome to PlaceTrack v0.0.4")
applications = []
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
        count = int(input("Enter the number of applications: "))

        for i in range(count):
            application = {}
            application["company_name"] = input("Enter Company Name: ").strip()
            application["role"] = input("Enter Your Role: ").strip()
            application["location"] = input("Enter Location: ").strip()
            application["date"] = input("Enter Date: ").strip()
            application["status"] = input("Enter Status: ").strip()
            applications.append(application)
            print()
        print("All Applications Added Successfully.")
    elif choice == "2":
        if not applications:
            print("No applications found.")
            continue
        print()
        print("======= APPLICATION DETAILS =======")
        for i, application in enumerate(applications, start=1):
            print(f"\nApplication {i}")
            print()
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
from datetime import datetime

def delete_application(applications):
    if not applications:
        print("Applications Not Found.")
        return
    view_applications(applications)
    try:
        number = int(input("Select an appplication number to delete: "))
    except ValueError:
        print("Invalid Input")
    else:
        if (len(applications)>=number>0):
            application = applications[number-1]
            display_application(application,number)
            while True:
                confirmation = input("Are you sure you want to delete this application? (Y/N): ").strip().upper()
                if confirmation == "Y":
                    del applications[number-1]
                    print("Application Deleted Successfully.")
                    print(f"Remaining Applications: {len(applications)}")
                    break
                elif confirmation == "N":
                    print("Deletion Cancelled.")
                    print(f"Remaining Applications: {len(applications)}")
                    return
                else:
                    print("Invalid confirmation. Enter Y or N.")
                    continue
                    
        else :
            print("Invalid Application Number.")

def update_application(applications):
    if not applications:
        print("No applications found.")
        return
    view_applications(applications)
    try:    
        number = int(input("Enter the application number: "))
    except ValueError:
        print("Invalid input")
    else:
        if (len(applications)>=number>0):
            application = applications[number - 1]
            print("""
            ======= UPDATE APPLICATION =======
                1. Company Name
                2. Roll Number
                3. Location
                4. Date
                5. Status
                6. Cancel
            ==================================
            """)
            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Incorrect choice")
            else:
                if choice == 1:
                    company_name = get_required_field("Enter Company Name: ")
                    application["company_name"] = company_name
                    print("Application Updated Successfully")
                    display_application(application,number)
                elif choice == 2:
                    roll_no = get_required_field("Enter Roll Number: ")
                    application["roll_no"] = roll_no
                    print("Application Updated Successfully")
                    display_application(application,number)
                elif choice == 3:
                    location = get_required_field("Enter Location: ")
                    application["location"] = location
                    print("Application Updated Successfully")
                    display_application(application,number)
                elif choice == 4:
                    formatted_date = get_valid_date()
                    application["date"] = formatted_date
                    print("Application Updated Successfully")
                    display_application(application,number)
                elif choice == 5:
                    print("\nAllowed statuses:", ", ".join(valid_statuses))
                    status = get_valid_status()
                    application["status"] = status
                    print("Application Updated Successfully")
                    display_application(application,number)
                elif choice == 6:
                    print("Update cancelled.")
                    return
                else:
                    print("Invalid choice")
        else:
            print("invalid application number")
            
def display_application(application, i):
    print(f"\nApplication {i}")
    print("-----------------------------------")
    print(f"Company  : {application['company_name']}")
    print(f"roll_no  : {application['roll_no']}")
    print(f"Location : {application['location']}")
    print(f"Date     : {application['date']}")
    print(f"Status   : {application['status']}")

def filter_applications(applications):
    if not applications:
        print("No applications found.")
        return
    status = get_valid_status()
    count = 0
    for i, application in enumerate(applications, start=1):
        if (application["status"] == status):
            count += 1
            display_application(application, i)
    
    print(f"\nTotal applications: {count}")
    if count == 0:
        print("No Matching Applications Found")

def display_menu():
    print("""
        ========== MAIN MENU ==========
        1. Add Application
        2. View All Applications
        3. Search by Company
        4. Filter by Status
        5. Update Application
        6. Delete Application
        7. Exit
        ===============================
        """)

def search_applications(applications):
    if not applications:
        print("No applications found.")
        return
    company_name = get_required_field("Enter Company Name: ")
    count = 0
    for i, application in enumerate(applications, start=1):
        if (company_name.lower() in application["company_name"].lower()):
            count += 1
            display_application(application, i)
    
    print(f"\nTotal applications: {count}")
    if count == 0:
        print("No Matching Applications Found")

def get_application_count():
    while True: 
        try:
            count = int(input("Enter count: "))
        except ValueError:
            print("Enter a valid integer.")
        else:
            if 1 <= count <= 100:
                return count
            else:
                print("Count must be between 1 and 100.")

def get_required_field(prompt):
    while True:
        value = input(prompt).strip()

        if not value:
            print("This field cannot be empty.")
        else:
            return value
        
def get_valid_date():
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
            
            return formatted_date
        except ValueError:
            print("Invalid date. Enter a valid DD-MM-YYYY date.")

def get_valid_status():
    while True:
        status = input("Enter Status: ").strip().capitalize()
        if not status:
            print("Status cannot be empty.")
        elif status not in valid_statuses:
            print("Invalid status.")
            print("Allowed statuses:", ", ".join(valid_statuses))
        else:
            return status
        
def add_applications(applications):
    count = get_application_count()

    for i in range(count):
        application = {}

        # Collect and validate application details
        print(f"\nEnter details for Application {i + 1}")
        
        # Validate company name
        company_name = get_required_field("Enter Company Name: ")
        application["company_name"] = company_name
        

        # Validate roll_no
        roll_no = get_required_field("Enter Roll Number: ")
        application["roll_no"] = roll_no

        # Validate location
        location = get_required_field("Enter Location: ")
        application["location"] = location

        # Validate date
        formatted_date = get_valid_date()
        application["date"] = formatted_date

        # Validate and normalize status
        print("\nAllowed statuses:", ", ".join(valid_statuses))
        status = get_valid_status()
        application["status"] = status

        applications.append(application)
        print(f"Application {i + 1} added successfully.")

def view_applications(applications):
    if not applications:
        print("No applications found.")
        return
        
    print("\n======= APPLICATION DETAILS =======")

    for i, application in enumerate(applications, start=1):
        display_application(application, i)

    print(f"\nTotal applications: {len(applications)}")

valid_statuses = [
    "Applied",
    "Interviewing",
    "Offered",
    "Rejected",
    "Withdrawn",
]

def main():
    print("Welcome to PlaceTrack v0.0.9")

    applications = []
    
    while True:
        display_menu()

        choice = input("Enter your choice number: ").strip()

        if choice == "1":
            add_applications(applications)    
            print("\nAll applications added successfully.")

        elif choice == "2":
            view_applications(applications)

        elif choice == "3":
            search_applications(applications)

        elif choice == "4":
            filter_applications(applications)
            
        elif choice == "5":
            update_application(applications)

        elif choice == "6":
            delete_application(applications)

        elif choice == "7":

            print("Thank you for using PlaceTrack!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
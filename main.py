from datetime import datetime
import json
import uuid
import os
from config import FILE_NAME, valid_statuses
from storage import validate_application, load_applications, save_applications

def update_field(applications, application, key, new_value):
    old_value = application[key]
    application[key] = new_value
    save = save_applications(applications)
    if save:
        return True
    else:
        application[key] = old_value
        return False

def find_application_by_id(applications, application_id):
    for application in applications:
        if application["application_id"] == application_id:
            return application
    return None
               
def delete_application(applications):
    if not applications:
        print("Applications Not Found.")
        return
    view_applications(applications)
    try:
        number = int(input("Select an application number to delete: "))
    except ValueError:
        print("Invalid Input")
    else:
        if (len(applications)>=number>0):
            application = applications[number-1]
            display_application(application,number)
            while True:
                confirmation = input("Are you sure you want to delete this application? (Y/N): ").strip().upper()
                if confirmation == "Y":
                    deleted = applications[number-1] 
                    del applications[number-1]
                    save = save_applications(applications)
                    if save:
                        print("Application Deleted Successfully.")
                        print(f"Remaining Applications: {len(applications)}")
                        break
                    else:
                        print(f"deleted application: {deleted} but not saved")
                        applications.insert(number - 1, deleted)
                        break
                elif confirmation == "N":
                    print("Deletion Cancelled.")
                    print(f"Remaining Applications: {len(applications)}")
                    return
                else:
                    print("Invalid confirmation. Enter Y or N.")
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

                    if update_field(applications, application, "company_name", company_name):
                        print("Application Updated Successfully")
                        display_application(application, number)
                elif choice == 2:
                    roll_no = get_required_field("Enter Roll Number: ")
                    if update_field(applications, application,"roll_no", roll_no):
                        print("Application Updated Successfully")
                        display_application(application, number)    
                elif choice == 3:
                    location = get_required_field("Enter Location: ")
                    if update_field(applications, application, "location", location):
                        print("Application Updated Successfully")
                        display_application(application, number)
                elif choice == 4:
                    formatted_date = get_valid_date()
                    if update_field(applications, application, "date", formatted_date):
                        print("Application Updated Successfully")
                        display_application(application, number)
                elif choice == 5:
                    print("\nAllowed statuses:", ", ".join(valid_statuses))
                    status = get_valid_status()
                    if update_field(applications, application, "status", status):
                        print("Application Updated Successfully")
                        display_application(application, number)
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
    print(f"application_id: {application['application_id']}")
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
            if parsed_date.date() > datetime.now().date():
                print("the application date is in the future.")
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
    confirm = 0

    for i in range(count):
        application = {}

        # Collect and validate application details
        print(f"\nEnter details for Application {i + 1}")
        
        # Validate company name
        company_name = get_required_field("Enter Company Name: ")
        application["company_name"] = company_name
        
        #Universally Unique Identifier
        id = str(uuid.uuid4())
        application['application_id'] = id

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
        save = save_applications(applications)
        if save:
            print(f"Application {i + 1} added successfully.")
            confirm += 1
        else:
            print("Application not saved.")
            applications.pop()
            
    return confirm

def view_applications(applications):
    if not applications:
        print("No applications found.")
        return
        
    print("\n======= APPLICATION DETAILS =======")

    for i, application in enumerate(applications, start=1):
        display_application(application, i)

    print(f"\nTotal applications: {len(applications)}")

def main():
    print("Welcome to PlaceTrack v0.0.10")
    
    applications = load_applications()

    if applications is not None : 
        while True:
            display_menu()

            choice = input("Enter your choice number: ").strip()

            if choice == "1":
                added = add_applications(applications)    
                if added:
                    print(f"\n {added} applications added successfully.")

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
    else:
        return  
                
if __name__ == "__main__":
    main()
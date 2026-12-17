import os
from config import valid_statuses, FILE_NAME
import json
from datetime import datetime

def validate_application(application):
    required_keys = {
    "application_id",
    "company_name",
    "roll_no",
    "location",
    "date",
    "status"
    }
    if not isinstance(application, dict):
        return False

    if not required_keys.issubset(application.keys()):
        return False
    for key in required_keys:
        value = application[key]

        if not isinstance(value, str):
            return False

        if not value.strip():
            return False
    if application["status"] not in valid_statuses:
            return False
    try:
        parsed_date = datetime.strptime(application["date"], "%d-%m-%Y")
        formatted_date = (
                    f"{parsed_date.day:02d}-"
                    f"{parsed_date.month:02d}-"
                    f"{parsed_date.year:04d}"
                )
        if application["date"] != formatted_date:
            return False
        if parsed_date.date() > datetime.now().date():
            return False
    except ValueError:
                return False
    return True

def load_applications():
    try:
        with open(FILE_NAME, "r", encoding = "utf-8") as file:
            data = json.load(file)

            if not isinstance(data, list):
                print("Data must be a list.")
                return None

            for application in data:
                if not validate_application(application):
                    print("Invalid application data.")
                    return None
            return data
            
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON Data.")
        return None
    except OSError:
        print("Disk full or other filesystem failure")
    except UnicodeDecodeError as error:
        print(error)
        return None

def save_applications(applications):
    try:
        with open("applications.tmp", "w", encoding = "utf-8") as file:
            json.dump(applications,file,indent=4)    
        os.replace("applications.tmp", FILE_NAME)
        return True
        
    except FileNotFoundError:
        print("File not Found.")
        return False
    except OSError as error:
        print(error)
        return False
    finally:
        try:
            if os.path.exists("applications.tmp"):
                os.remove("applications.tmp")
        except OSError as error:
                print(error)
 

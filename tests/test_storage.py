from storage import validate_application
import pytest
import storage

def test_save_and_load(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    applications = [{
            "application_id": "neeiogtjwj9845gfiirne",
            "company_name": "Amazon",
            "roll_no": "46",
            "location": "Delhi",
            "date": "12-10-2022",
            "status": "Applied"
        }]
    assert storage.save_applications(applications) == True
    loaded_data = storage.load_applications()
    assert loaded_data == applications

def test_valid_application():
    application = {
        "application_id": "neeiogtjwj9845gfiirne",
        "company_name": "Amazon",
        "roll_no": "46",
        "location": "Delhi",
        "date": "12-10-2022",
        "status": "Applied"
    }

    assert validate_application(application) == True

def test_invalid_status():
    application = {
            "application_id": "neeiogtjwj9845gfiirne",
            "company_name": "Amazon",
            "roll_no": "46",
            "location": "Delhi",
            "date": "12-10-2022",
            "status": "hello"
        }
    assert validate_application(application) == False

def test_missing_required_key():
    application = {
                "application_id": "neeiogtjwj9845gfiirne",
                "roll_no": "46",
                "location": "Delhi",
                "date": "12-10-2022",
                "status": "Applied"
            }
    assert validate_application(application) == False

def test_invalid_date_format():
    application = {
            "application_id": "neeiogtjwj9845gfiirne",
            "company_name": "Amazon",
            "roll_no": "46",
            "location": "Delhi",
            "date": "1-2-2022",
            "status": "Applied"
        }
    
    assert validate_application(application) == False

def test_invalid_calendar_date():
    application = {
                "application_id": "neeiogtjwj9845gfiirne",
                "company_name": "Amazon",
                "roll_no": "46",
                "location": "Delhi",
                "date": "31-02-2022",
                "status": "Applied"
            }
        
    assert validate_application(application) == False

def test_future_date():
    application = {
                    "application_id": "neeiogtjwj9845gfiirne",
                    "company_name": "Amazon",
                    "roll_no": "46",
                    "location": "Delhi",
                    "date": "12-10-2047",
                    "status": "Applied"
                }
            
    assert validate_application(application) == False
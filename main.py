print("Welcome to PlaceTrack v0.0.3")
applications = []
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
print()
print("======= APPLICATION DETAILS =======")
for i, application in enumerate(applications, start=1):
    print(f"\nApplication {i}")
    print()
    print(f"Company : {application["company_name"]}")
    print(f"Role : {application["role"]}")
    print(f"Location : {application["location"]}")
    print(f"Date : {application["date"]}")
    print(f"Status : {application["status"]}")
print(f"\nTotal applications: {len(applications)}")
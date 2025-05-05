from model.administrator import Administrator
from dao.user_dao import find_user_by_email_and_password

def login():
    email = input("Email: ")
    password = input("Password: ")

    if email == "admin@monash.edu" and password == "Monash1234!":
        return Administrator("System", "Admin", email, "0400000000", password)

    patient_data = find_user_by_email_and_password(email, password)
    if patient_data:
        return patient_data

    print("Invalid credentials.")
    input("\nPress Enter to return to the menu...")
    return None

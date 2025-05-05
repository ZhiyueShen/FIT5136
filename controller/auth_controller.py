from model.administrator import Administrator
from dao.user_dao import find_user_by_email_and_password

def login():
    # ---------------------------------------------------------------------
    # Capture credentials from stdin
    # ---------------------------------------------------------------------
    email = input("Email: ")
    password = input("Password: ")
    # ---------------------------------------------------------------------
    # Admin back‑door (development only)
    # ---------------------------------------------------------------------
    if email == "admin@monash.edu" and password == "Monash1234!":
        # Create a transient Administrator object – in a real system this
        # would be fetched from persistent storage.
        return Administrator("System", "Admin", email, "0400000000", password)

    # ---------------------------------------------------------------------
    # Patient authentication – delegate to DAO layer
    # ---------------------------------------------------------------------
    patient_data = find_user_by_email_and_password(email, password)
    if patient_data:
        # DAO returns a fully populated Patient instance (or subclass)
        return patient_data
    # ---------------------------------------------------------------------
    # Failure path – communicate and pause for user acknowledgement
    # ---------------------------------------------------------------------
    print("Invalid credentials.")
    input("\nPress Enter to return to the menu...")
    return None

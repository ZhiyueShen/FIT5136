# controller/patient_controller.py
from utils.ui_helper import print_header
class PatientController:
    @staticmethod
    def run(patient):
        while True:
            print_header("Monash Patient Management System")

            print(f"Welcome, {patient.get_full_name()}! You are logged in as patient.")
            print("1. View My Information")
            print("2. Logout")
            choice = input("Enter your choice: ")

            if choice == "1":
                print("\n--- Your Profile ---")
                print(patient.get_full_information())
                input("\nPress Enter to return to the menu...")
            elif choice == "2":
                print("You have been logged out.\n")
                break
            else:
                print("Invalid choice. Please try again.")
                

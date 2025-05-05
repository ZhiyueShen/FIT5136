# controller/system_controller.py
from controller.auth_controller import login
from controller.patient_controller import PatientController
from utils.ui_helper import print_header



class SystemController:
    def __init__(self):
        self.current_user = None

    def run(self):
        while True:
            print_header("Monash Patient Management System")

            print("1. Login")
            print("2. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                self.current_user = login()
                if self.current_user:
                    print(f"\nWelcome, {self.current_user.get_full_name()}! You are logged in as {self.current_user.role}.\n")

                    if self.current_user.role == "admin":
                         print("You are logged in as admin")

                    elif self.current_user.role == "patient":
                        print("You are logged in as patient")
                        PatientController.run(self.current_user)
                    else:
                        print("Unknown role. Logging out...")
                        self.current_user = None
                        input("\nPress Enter to return to the menu...")
            elif choice == "2":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Please try again.")

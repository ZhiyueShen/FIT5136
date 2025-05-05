# controller/system_controller.py
from controller.auth_controller import login
from controller.patient_controller import PatientController
from utils.ui_helper import print_header



class SystemController:
    """Entry‑point menu controller for the application."""

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------
    def __init__(self):
        # The currently authenticated user object (or *None* if logged out)
        self.current_user = None

    # ------------------------------------------------------------------
    # Public interface
    # ------------------------------------------------------------------
    def run(self):
        """Main loop – blocks until the user chooses *Exit*."""
        while True:
            # ------------------------------------------------------------------
            # Render header and primary menu
            # ------------------------------------------------------------------
            print_header("Monash Patient Management System")

            print("1. Login")
            print("2. Exit")
            choice = input("Enter your choice: ")

            # ------------------------------------------------------------------
            # Menu handling
            # ------------------------------------------------------------------

            if choice == "1":
                # Delegate credential capture/verification to auth layer
                self.current_user = login()
                if self.current_user:
                    # Greeting once authentication succeeds
                    print(f"\nWelcome, {self.current_user.get_full_name()}! You are logged in as {self.current_user.role}.\n")

                    # ----------------------------------------------------------
                    # Role‑based routing
                    # ----------------------------------------------------------
                    if self.current_user.role == "admin":
                        # TODO: Replace with real AdminController when ready
                         print("You are logged in as admin")
                         input("\nPress Enter to return to the menu…")

                    elif self.current_user.role == "patient":
                        print("You are logged in as patient")
                        PatientController.run(self.current_user)
                    else:
                        # Unknown/unsupported role safeguard
                        print("Unknown role. Logging out...")
                        self.current_user = None
                        input("\nPress Enter to return to the menu...")
            elif choice == "2":
                # Graceful termination
                print("Goodbye!")
                break
            else:
                # Defensive programming – catch bad menu selections
                print("Invalid option. Please try again.")

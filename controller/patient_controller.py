# controller/patient_controller.py
from utils.ui_helper import print_header
class PatientController:
    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------
    @staticmethod
    def run(patient):
        # ----------------------------------------------------------------
        # Render static header and dynamic greeting
        # ----------------------------------------------------------------
        while True:
            print_header("Monash Patient Management System")

            print(f"Welcome, {patient.get_full_name()}! You are logged in as patient.")
            # Main action menu
            print("1. View My Information")
            print("2. Logout")

            # ----------------------------------------------------------------
            # Action selection
            # ----------------------------------------------------------------
            choice = input("Enter your choice: ")

            if choice == "1":
                # Display the patient's profile in a dedicated section
                print("\n--- Your Profile ---")
                print(patient.get_full_information())
                # Block until the user acknowledges, to avoid abrupt screen
                # clearing in some terminals.
                input("\nPress Enter to return to the menu...")
            elif choice == "2":
                # Graceful exit back to the authentication layer
                print("You have been logged out.\n")
                break
            else:
                # Any other input is considered invalid
                print("Invalid choice. Please try again.")
                

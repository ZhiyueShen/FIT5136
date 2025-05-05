from dao.file_helper import read_csv
from model.patient import Patient
from model.administrator import Administrator

USER_CSV_PATH = "data/users.csv"

def find_user_by_email_and_password(email, password):
    records = read_csv(USER_CSV_PATH)
    for row in records:
        if row["email"] == email and row["password"] == password:
            role = row.get("role", "")
            if role == "admin":
                return Administrator(
                    row["first_name"],
                    row["last_name"],
                    row["email"],
                    row["mobile_number"],
                    row["password"]
                )
            elif role == "patient":
                return Patient(
                    row["first_name"],
                    row["last_name"],
                    row["email"],
                    row["mobile_number"],
                    row["password"],
                    row["date_of_birth"],
                    row.get("gender"),
                    row.get("address")
                )
    return None

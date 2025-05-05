from model.user import User

class Patient(User):
    def __init__(self, first_name, last_name, email, mobile_number, password,
                 date_of_birth, gender=None, address=None):
        super().__init__(first_name, last_name, email, mobile_number, password)
        self.date_of_birth = date_of_birth
        self.gender = gender
        self.address = address
    def get_full_information(self):
        return (
            f"Role: Patient\n"
            f"Name: {self.get_full_name()}\n"
            f"Email: {self.email}\n"
            f"Mobile: {self.mobile_number}\n"
            f"Date of Birth: {self.date_of_birth}\n"
            f"Gender: {self.gender or 'N/A'}\n"
            f"Address: {self.address or 'N/A'}"
        )

    @property
    def role(self):
        return "patient"

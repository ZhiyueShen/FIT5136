from model.user import User

class Administrator(User):
    def __init__(self, first_name, last_name, email, mobile_number, password):
        super().__init__(first_name, last_name, email, mobile_number, password)

    @property
    def role(self):
        return "admin"

from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, first_name, last_name, email, mobile_number, password):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.mobile_number = mobile_number
        self.password = password

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    @abstractmethod
    def role(self):
        pass

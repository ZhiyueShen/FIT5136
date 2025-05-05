from model.user import User
"""
Administrator Model

This module defines the Administrator class which inherits from the base User class.
It represents administrator users in the Monash Patient Management System.

"""
class Administrator(User):
    """Administrator class for system administrators."""

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------
    def __init__(self, first_name, last_name, email, mobile_number, password):
        """
               Initialize a new Administrator instance.

               Args:
                   first_name: Administrator's first name
                   last_name: Administrator's last name
                   email: Administrator's email address
                   mobile_number: Administrator's mobile phone number
                   password: Administrator's account password
               """
        super().__init__(first_name, last_name, email, mobile_number, password)

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------
    @property
    def role(self):
        return "admin"

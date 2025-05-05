from abc import ABC, abstractmethod

class User(ABC):
    """Abstract representation of an application user.

    Parameters
    ----------
    first_name : str
        User's given name.
    last_name : str
        User's family name.
    email : str
        Primary email address used for authentication and notifications.
    mobile_number : str
        Contact telephone number in international (E.164) format.
    password : str
        *Hashed* password string used for authentication.

    Subclasses must implement the :pyattr:`role` property to indicate
    the user's permission level within the system (e.g., *admin*,
    *customer*, *staff*).
    """
    def __init__(self, first_name, last_name, email, mobile_number, password):
        """Instantiate a :class:`User` object with core identity details."""

        # Store basic identity information
        self.first_name = first_name
        self.last_name = last_name
        # Contact details — used for notifications/login recovery
        self.email = email
        self.mobile_number = mobile_number
        # SECURITY WARNING: This should be a hash, *never* plaintext
        self.password = password


    # ---------------------------------------------------------------------
    # Convenience methods
    # ---------------------------------------------------------------------
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    # ---------------------------------------------------------------------
    # Abstract interface
    # ---------------------------------------------------------------------
    @property
    @abstractmethod
    def role(self):
        pass

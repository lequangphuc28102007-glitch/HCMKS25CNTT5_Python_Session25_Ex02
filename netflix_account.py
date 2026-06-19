class NetflixAccount:
    """
    Netflix Account Management System
    """

    # Class Attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        """
        Initialize Netflix account.
        """

        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    # ==================================
    # Property: Password
    # ==================================

    @property
    def password(self):
        """
        Hide real password.
        """
        return "********"

    @password.setter
    def password(self, new_password):
        """
        Validate password length.
        """

        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    # ==================================
    # Property: Plan (Read Only)
    # ==================================

    @property
    def plan(self):
        """
        Read-only subscription plan.
        """
        return self.__plan

    # ==================================
    # Static Method
    # ==================================

    @staticmethod
    def validate_email(email):
        """
        Validate email format.
        """

        return (
            "@" in email
            and "." in email
        )

    # ==================================
    # Class Method
    # ==================================

    @classmethod
    def update_max_profiles(cls, new_limit):
        """
        Update maximum profiles globally.
        """
        cls.max_profiles = new_limit

    # ==================================
    # Instance Methods
    # ==================================

    def add_profile(self, profile_name):
        """
        Add viewer profile.
        """

        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(
                "Đã đạt giới hạn số lượng Profile "
                "trên tài khoản này"
            )
            return False

        self.profiles.append(profile_name)
        return True

    def upgrade_plan(self, new_plan):
        """
        Upgrade subscription plan.
        """

        valid_plans = [
            "Basic",
            "Standard",
            "Premium"
        ]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return False

        self.__plan = new_plan
        return True

    def display_info(self):
        """
        Display account information.
        """

        print("\n--- ACCOUNT INFORMATION ---")
        print(f"Platform: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"Plan: {self.plan}")

        if self.profiles:
            print("Profiles:")
            for profile in self.profiles:
                print(f"- {profile}")
        else:
            print("Profiles: None")

        print(
            f"Current Limit: "
            f"{NetflixAccount.max_profiles}"
        )
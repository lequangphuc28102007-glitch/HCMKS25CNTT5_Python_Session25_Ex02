from netflix_account import NetflixAccount


def display_menu():
    """
    Display main menu.
    """




def get_menu_choice():
    """
    Validate menu choice.
    """

    while True:
        try:
            choice = int(
                input("Chọn chức năng (1-6): ")
            )

            if 1 <= choice <= 6:
                return choice

            print("Vui lòng nhập từ 1 đến 6.")

        except ValueError:
            print("Vui lòng nhập số hợp lệ.")


def account_exists(account):
    """
    Check account existence.
    """

    if account is None:
        print(
            "Vui lòng đăng ký tài khoản trước "
            "(Chức năng 1)"
        )
        return False

    return True


def register_account():
    """
    Register Netflix account.
    """

    print("\n--- REGISTER ACCOUNT ---")

    while True:

        email = input("Nhập email: ")

        if NetflixAccount.validate_email(email):
            break

        print(
            "Email không hợp lệ, vui lòng "
            "chứa ký tự '@' và '.'"
        )

    account = NetflixAccount(email)

    while True:

        try:

            password = input(
                "Nhập mật khẩu: "
            )

            account.password = password
            break

        except ValueError as error:
            print(error)

    print("Đăng ký tài khoản thành công!")

    return account


def add_profile(account):
    """
    Add new profile.
    """

    print("\n--- ADD PROFILE ---")

    profile_name = input(
        "Nhập tên profile: "
    )

    if account.add_profile(profile_name):
        print("Thêm profile thành công!")


def upgrade_plan(account):
    """
    Upgrade subscription plan.
    """

    print("\n--- UPGRADE PLAN ---")

    print("1. Basic")
    print("2. Standard")
    print("3. Premium")

    plan_choice = input(
        "Chọn gói cước: "
    )

    plans = {
        "1": "Basic",
        "2": "Standard",
        "3": "Premium"
    }

    if plan_choice not in plans:
        print("Lựa chọn không hợp lệ")
        return

    if account.upgrade_plan(
        plans[plan_choice]
    ):
        print(
            f"Nâng cấp thành công: "
            f"{account.plan}"
        )


def update_policy():
    """
    Update Netflix profile limit.
    """

    print(
        "\n--- UPDATE NETFLIX POLICY ---"
    )

    print(
        f"Giới hạn hiện tại: "
        f"{NetflixAccount.max_profiles}"
    )

    try:

        new_limit = int(
            input(
                "Nhập giới hạn mới: "
            )
        )

        if new_limit <= 0:
            print(
                "Giới hạn phải lớn hơn 0"
            )
            return

        NetflixAccount.update_max_profiles(
            new_limit
        )

        print(
            f"Đã cập nhật giới hạn "
            f"Profile toàn hệ thống thành "
            f"{new_limit}"
        )

    except ValueError:
        print("Dữ liệu không hợp lệ")


def main():
    """
    Main program.
    """

    current_account = None

    while True:

        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")

        choice = get_menu_choice()

        match choice:

            case 1:
                current_account = (
                    register_account()
                )

            case 2:
                if account_exists(
                    current_account
                ):
                    current_account.display_info()

            case 3:
                if account_exists(
                    current_account
                ):
                    add_profile(
                        current_account
                    )

            case 4:
                if account_exists(
                    current_account
                ):
                    upgrade_plan(
                        current_account
                    )

            case 5:
                update_policy()

            case 6:
                print(
                    "Cảm ơn bạn đã sử dụng "
                    "Netflix Account Manager!"
                )
                break


if __name__ == "__main__":
    main()
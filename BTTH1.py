class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        cleaned_name = " ".join(new_name.strip().split())

        if cleaned_name == "":
            print("Tên tài khoản không được để trống")
            return

        self._account_name = cleaned_name.upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return False

        cls.transaction_fee = new_fee
        return True

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total = amount + BankAccount.transaction_fee

        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False

        self.__balance -= total
        return True

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def open_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")

    while True:
        account_number = input("Nhập số tài khoản 10 chữ số: ")

        if BankAccount.validate_account_number(account_number):
            break

        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")

    account_name = input("Nhập tên chủ tài khoản: ")

    account = BankAccount(account_number, account_name)

    print("\nMở tài khoản thành công!")
    print(f"Số tài khoản: {account.account_number}")
    print(f"Tên chủ tài khoản: {account.account_name}")

    return account


def show_account_info(account):
    if account is None:
        print("\nHệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    account.display_info()


def transaction(account):
    if account is None:
        print("\nHệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")

    transaction_choice = input("Chọn loại giao dịch (1-2): ")

    try:
        amount = int(input("Nhập số tiền giao dịch: "))

        if transaction_choice == "1":
            if account.deposit(amount):
                print(f"Nạp tiền thành công: +{amount:,} VND")
                print(f"Số dư mới: {account.balance:,} VND")

        elif transaction_choice == "2":
            if account.withdraw(amount):
                print(f"Rút tiền thành công: -{amount:,} VND")
                print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
                print(f"Số dư mới: {account.balance:,} VND")

        else:
            print("Lựa chọn không hợp lệ")

    except ValueError:
        print("Vui lòng nhập số hợp lệ")


def update_account_name(account):
    if account is None:
        print("\nHệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")

    old_name = account.account_name
    new_name = input("Nhập tên mới: ")

    account.account_name = new_name

    if old_name != account.account_name:
        print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def update_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")

    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))

        if BankAccount.update_transaction_fee(new_fee):
            print(
                f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND"
            )
        else:
            print(
                f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND"
            )

    except ValueError:
        print("Phí giao dịch phải là số nguyên")


def main():
    current_account = None

    while True:
        print("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
""")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            current_account = open_account()

        elif choice == "2":
            show_account_info(current_account)

        elif choice == "3":
            transaction(current_account)

        elif choice == "4":
            update_account_name(current_account)

        elif choice == "5":
            update_fee()

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ")


main()
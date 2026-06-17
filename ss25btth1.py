"""
PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP - VIETCOMBANK DIGIBANK SIMULATOR

1. THIẾT KẾ CLASS BANKACOUNT:
   - Class Attributes: bank_name, transaction_fee (dùng chung toàn hệ thống)
   - Instance Attributes: account_number, _account_name, __balance (private - name mangling)
   
2. CÁC DECORATOR:
   @property balance: Chỉ đọc số dư (read-only). Không có setter ngăn thao tác trực tiếp.
   @property & @setter account_name: Tự chuẩn hóa dữ liệu (strip, upper) khi gán.
   @staticmethod validate_account_number: Kiểm tra dữ liệu độc lập (không cần instance/class).
   @classmethod update_transaction_fee: Thay đổi class attribute, ảnh hưởng toàn bộ instance.
"""

class BankAccount:
    """Lớp quản lý tài khoản ngân hàng Vietcombank"""
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__balance = 0
        self._account_name = ""
        self.account_name = account_name

    # @property: Cho phép truy cập balance như thuộc tính (read-only)
    @property
    def balance(self):
        return self.__balance

    # @property & @setter: Tự chuẩn hóa tên (strip, upper)
    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        cleaned = " ".join(new_name.strip().split())
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned.upper()

    # @staticmethod: Kiểm tra độc lập, không cần instance hoặc class
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # @classmethod: Thay đổi thuộc tính class, ảnh hưởng tất cả instance
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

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
        print(f"\n--- THÔNG TIN TÀI KHOẢN ---\nNgân hàng: {BankAccount.bank_name}\n"
              f"Số tài khoản: {self.account_number}\nTên chủ tài khoản: {self.account_name}\n"
              f"Số dư hiện tại: {self.balance:,} VND\nPhí giao dịch: {BankAccount.transaction_fee:,} VND")

def create_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        account_number = input("Nhập số tài khoản 10 chữ số: ")
        if BankAccount.validate_account_number(account_number):
            break
        print("Số tài khoản không hợp lệ!")

    account_name = input("Nhập tên chủ tài khoản: ")
    account = BankAccount(account_number, account_name)
    print(f"Mở tài khoản thành công!\nSố tài khoản: {account.account_number}\n"
          f"Tên chủ tài khoản: {account.account_name}")
    return account


def show_account_info(account):
    if not account:
        print("Hệ thống chưa có thông tin tài khoản")
        return
    account.display_info()


def transaction_menu(account):
    if not account:
        print("Hệ thống chưa có thông tin tài khoản")
        return

    choice = input('''
--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
Chọn loại giao dịch (1-2):''')
    
    try:
        amount = int(input("Nhập số tiền giao dịch: "))
    except ValueError:
        print("Số tiền không hợp lệ")
        return

    if choice == "1":
        if account.deposit(amount):
            print(f"Nạp tiền thành công: +{amount:,} VND\nSố dư mới: {account.balance:,} VND")
    elif choice == "2":
        if account.withdraw(amount):
            print(f"Rút tiền thành công: -{amount:,} VND\nPhí giao dịch: {BankAccount.transaction_fee:,} VND\n"
                  f"Số dư mới: {account.balance:,} VND")
        else:
            print(f"Số dư mới: {account.balance:,} VND")
    else:
        print("Lựa chọn không hợp lệ")


def update_account_name(account):
    if not account:
        print("Hệ thống chưa có thông tin tài khoản")
        return

    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    old_name = account.account_name
    account.account_name = new_name
    
    if old_name != account.account_name:
        print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def update_system_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
    except ValueError:
        print("Phí giao dịch không hợp lệ")
        return

    if new_fee < 0:
        print(f"Phí giao dịch không được âm\nPhí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
        return

    BankAccount.update_transaction_fee(new_fee)
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")

def main():
    current_account = None

    while True:
        choice = input('''
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): ''')

        match choice:
            case "1":
                current_account = create_account()
            case "2":
                show_account_info(current_account)
            case "3":
                transaction_menu(current_account)
            case "4":
                update_account_name(current_account)
            case "5":
                update_system_fee()
            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Vui lòng chọn từ 1 đến 6")

if __name__ == "__main__":
    main()
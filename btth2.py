atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee
    
    if amount % 50000 != 0:
        return "INVALID_MULTIPLIER"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        
        match choice:
            case "1":
                display_balances()
                
            case "2":
                print("\n--- NẠP TIỀN ---")
                try:
                    amount = int(input("Nhập số tiền muốn nạp: "))
                    if amount <= 0:
                        print("Số tiền không hợp lệ")
                        continue
                    
                    if deposit_money(amount) == True:
                        print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
                except ValueError:
                    print("Số tiền không hợp lệ")
                    
            case "3":
                print("\n--- RÚT TIỀN ---")
                try:
                    amount = int(input("Nhập số tiền cần rút: "))
                    if amount <= 0:
                        print("Số tiền không hợp lệ")
                        continue
                    
                    status = check_withdrawal_rules(amount)
                    
                    match status:
                        case "INVALID_MULTIPLIER":
                            print("Số tiền rút phải là bội số của 50,000")
                        case "INSUFFICIENT_FUNDS":
                            print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                        case "ATM_OUT_OF_CASH":
                            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                        case "OK":
                            fee = 1100
                            total_deduction = amount + fee
                            
                            print("Giao dịch đang xử lý...")
                            execute_withdrawal(total_deduction, amount)
                            
                            print(f"Phí giao dịch: {fee:,} VND")
                            print(f"Bạn đã rút thành công {amount:,} VND.")
                            print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")
                except ValueError:
                    print("Số tiền không hợp lệ")
                    
            case "4":
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break
                
            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()
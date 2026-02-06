from database import init_db
from authentication import AuthService
from accounts import AccountService
from transaction import TransactionService
from exceptions import AuthenticationError, AccountError

# initialize database & tables
init_db()

auth = AuthService()
account = AccountService()
txn = TransactionService()

while True:
    print("\n1.Register  2.Login  3.Exit")
    choice = input("Choice: ")

    try:
        if choice == "1":
            auth.register(input("Username: "), input("Password: "))
            print("✅ Registration successful")

        elif choice == "2":
            user = input("Username: ")
            auth.login(user, input("Password: "))
            print("Login successful")

            acc_no = account.create_account(user)
            print("Account Number:", acc_no)

            while True:
                print("\n1.Deposit 2.Withdraw 3.Balance 4.History 5.Logout")
                ch = input("Choice: ")

                # -------- DEPOSIT --------
                if ch == "1":
                    try:
                        amt = float(input("Amount: "))
                    except ValueError:
                        print("Invalid input! Enter numeric value only.")
                        continue

                    if amt <= 0:
                        print("Amount must be greater than zero.")
                        continue

                    account.deposit(acc_no, amt)
                    txn.add(acc_no, "DEPOSIT", amt)
                    print("Deposit successful")

                # -------- WITHDRAW --------
                elif ch == "2":
                    try:
                        amt = float(input("Amount: "))
                    except ValueError:
                        print("Invalid input! Enter numeric value only.")
                        continue

                    if amt <= 0:
                        print("Amount must be greater than zero.")
                        continue

                    account.withdraw(acc_no, amt)
                    txn.add(acc_no, "WITHDRAW", amt)
                    print("Withdrawal successful")

                # -------- BALANCE --------
                elif ch == "3":
                    balance = account.balance(acc_no)
                    print(" Current Balance:", balance)

                # -------- TRANSACTION HISTORY --------
                elif ch == "4":
                    history = txn.history(acc_no)
                    if not history:
                        print(" No transactions found.")
                    else:
                        for t in history:
                            print(t)

                # -------- LOGOUT --------
                elif ch == "5":
                    print("Logged out successfully")
                    break

                else:
                    print("Invalid option")

        elif choice == "3":
            print("Thank you for using Bank Application System")
            break

        else:
            print("Invalid choice")

    except (AuthenticationError, AccountError) as e:
        print("⚠ Error:", e)

class BankAccount:
    def __init__(self, account_no, name, balance=0):
        self.account_no = account_no
        self.account_name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Rs. {amount} is deposited in your account. New Balance: Rs. {self.balance}")
        else:
            print("Invalid Amount... Please Try Again....")

    def withdrawal(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Rs. {amount} is withdrawn from your account. New Balance: Rs. {self.balance}")
        else:
            print("Insufficient Balance ... Try again")

    def check_balance(self):
        print(f"Current Balance: Rs. {self.balance}")

    def account_details(self):
        print("\n...... Account Details .........")
        print(f"Account Number :- {self.account_no}")
        print(f"Account Holder Name :- {self.account_name}")
        print(f"Balance :- {self.balance}")


# Inheritance: Saving Account
class SavingAccount(BankAccount):
    def __init__(self, account_no, name, balance=0, roi=0.03):
        super().__init__(account_no, name, balance)
        self.roi = roi  

    def add_interest(self):
        interest = self.balance * self.roi
        self.deposit(interest)
        print(f"Interest of {interest} added at ROI of {self.roi}")


# Inheritance: Current Account
class CurrentAccount(BankAccount):
    def __init__(self, account_no, name, balance=0, roi=0.05):
        super().__init__(account_no, name, balance)
        self.roi = roi

    def add_interest(self):
        interest = self.balance * self.roi
        self.deposit(interest)
        print(f"Interest of {interest} added at ROI of {self.roi}")


# Main Logic
if __name__ == "__main__":
    Account_dict = {}
    ans = 'Y'

    while ans == 'Y' or ans == 'y':
        print("\n\t\t\t Welcome To Bank Application ")
        print("\t\t\t 1. Create Saving Account")
        print("\t\t\t 2. Create Current Account")
        print("\t\t\t 3. Deposit Amount in Account")
        print("\t\t\t 4. Withdrawl Amount from Account")
        print("\t\t\t 5. Check Balance")
        print("\t\t\t 6. Show Account Details")
        print("\t\t\t 7. Exit")

        choice = int(input("Enter Your Choice :- "))

        if choice == 1:
            acct_no = input("Enter Account Number: ")
            if acct_no in Account_dict:
                print(f"{acct_no} is already exists... please try again")
                Account_dict[acct_no].account_details()
            else:
                acct_name = input("Enter Account Name: ")
                balance = int(input("enter Balance: "))
                Account_dict[acct_no] = SavingAccount(acct_no, acct_name, balance)
                Account_dict[acct_no].account_details()

        elif choice == 2:
            acct_no = input("Enter Account Number: ")
            if acct_no in Account_dict:
                print(f"{acct_no} is already exists... please try again")
                Account_dict[acct_no].account_details()
            else:
                acct_name = input("Enter Account Name: ")
                balance = int(input("enter Balance: "))
                Account_dict[acct_no] = CurrentAccount(acct_no, acct_name, balance)
                Account_dict[acct_no].account_details()

        elif choice == 3:
            acct_no = input("Enter Account Number: ")
            if acct_no in Account_dict:
                amt = float(input("Enter amount to deposit: "))
                Account_dict[acct_no].deposit(amt)
            else:
                print("Account not found!")

        elif choice == 4:
            acct_no = input("Enter Account Number: ")
            if acct_no in Account_dict:
                amt = float(input("Enter amount to withdraw: "))
                Account_dict[acct_no].withdrawal(amt)
            else:
                print("Account not found!")

        elif choice == 5:
            acct_no = input("Enter Account Number: ")
            if acct_no in Account_dict:
                Account_dict[acct_no].check_balance()
            else:
                print("Account not found!")

        elif choice == 6:
            acct_no = input("Enter Account Number: ")
            if acct_no in Account_dict:
                Account_dict[acct_no].account_details()
            else:
                print("Account not found!")

        elif choice == 7:
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid Choice!")

        ans = input("Do u want to Continue....Press 'Y' or 'N': ")
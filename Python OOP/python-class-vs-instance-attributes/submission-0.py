class BankAccount: 
    # TODO: Add class and instance attributes at their appropriate places
    total_accounts = 0
    total_balance = 0
    
    def __init__(self, name, balance) -> None:
        self.name = name
        self.balance = balance
        BankAccount.total_accounts +=1
        BankAccount.total_balance += balance


# TODO: Create two accounts
# TODO: Print the information using the mentioned format

acount1 = BankAccount("Alice", 1000)
acount2 = BankAccount("Bob", 2000)

print(f"{acount1.name}'s balance: ${acount1.balance}")
print(f"{acount2.name}'s balance: ${acount2.balance}")
print(f"Total Accounts: {BankAccount.total_accounts}")
print(f"Total Balance: ${BankAccount.total_balance}")


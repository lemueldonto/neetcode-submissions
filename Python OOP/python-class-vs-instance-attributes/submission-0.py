class BankAccount: 
    total_accounts = 0
    total_balance = 0
    
    def __init__(self, name: str, balance: int) -> None:
        self.__name = name
        self.__balance = balance
        BankAccount.total_accounts += 1
        BankAccount.total_balance += balance

    @property
    def name(self) -> str:
        return self.__name

    @property
    def balance(self) -> int:
        return self.__balance

alice = BankAccount('Alice', 1000)
bob = BankAccount('Bob', 2000)

print(f"Alice's balance: ${alice.balance}")
print(f"Bob's balance: ${bob.balance}")
print(f"Total Accounts: {BankAccount.total_accounts}")
print(f"Total Balance: ${BankAccount.total_balance}")

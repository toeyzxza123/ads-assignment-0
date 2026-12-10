def sum_even(numbers: list) -> int:
    """Return the sum of all even integers in the list.
    Return 0 if the list is empty or has no even numbers.
    """
    # TODO (Commit 2): Implement this function
    return sum(num for num in numbers if isinstance(num, int) and num % 2 == 0)
# commit 2 

class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        # TODO (Commit 3): Store owner and initial balance
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        # TODO (Commit 3): Implement deposit
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        # TODO (Commit 3): Implement withdraw
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self) -> float:
        """Return the current balance."""
        # TODO (Commit 3): Return balance
        return self.balance

print(sum_even([1, 2, 3, 4]))
acc = BankAccount("Test", 100)
acc.withdraw(40)
print(acc.get_balance())

#commit 3 ไม่ได้อ่านว่าต้อง commit 3 ครั้ง

from typing import List
class Bank:
    def __init__(self, balance: List[int]):
        self.b = [0] + balance
        self.n = len(balance)
    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if account1 > self.n or account2 > self.n or self.b[account1] < money:
            return False
        self.b[account1] -= money
        self.b[account2] += money
        return True
    def deposit(self, account: int, money: int) -> bool:
        if account > self.n:
            return False
        self.b[account] += money
        return True
    def withdraw(self, account: int, money: int) -> bool:
        if account > self.n or self.b[account] < money:
            return False
        self.b[account] -= money
        return True

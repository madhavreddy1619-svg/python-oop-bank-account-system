from bank_account import *

madhav = BankAccount(1000, "madhav")
reddy = BankAccount(2000, "reddy")

madhav.getBalance()
reddy.getBalance()

reddy.deposit(1000)

madhav.withdraw(1)
madhav.deposit(10000)

madhav.transfer(10, reddy)

sam = InterestRewardsAcct(1000, "sam")

sam.getBalance()

sam.deposit(100)

dave = BankAccount(500, "dave")
sam.transfer(100, dave)

john = SavingsAcct(100, "sam")

john.getBalance()

john.deposit(100)

john.transfer(100, sam)
john.transfer(100, sam)
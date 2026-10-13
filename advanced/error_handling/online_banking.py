class MoneyNotEnoughError(Exception):
    pass
class UnderageTransactionError(Exception):
    pass
class PINCodeError(Exception):
    pass
class MoneyIsNegativeError(Exception):
    pass


pin_code, balance, age = [int(x) for x in input().split(", ")]

MIN_AGE = 18

while True:
    line = input()
    if line == 'End':
        break
    command, money, *args = line.split("#")

    if command == 'Send Money':
        money = int(money)
        pin = int(args[0])
        if money > balance:
            raise MoneyNotEnoughError('Insufficient funds for the requested transaction')
        if pin != pin_code:
            raise PINCodeError('Invalid PIN code')
        if age < MIN_AGE:
            raise UnderageTransactionError('You must be 18 years or older to perform online transactions')
        balance -= money
        print(f'Successfully sent {int(money):.2f} money to a friend')
        print(f'There is {balance:.2f} money left in the bank account')

    elif command == 'Receive Money':
        money = int(money)
        if money < 0:
            raise MoneyIsNegativeError('The amount of money cannot be a negative number')
        balance += (money / 2)
        print(f"{money/2:.2f} money went straight into the bank account")






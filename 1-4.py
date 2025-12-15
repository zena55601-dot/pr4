class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance
    def deposit(self, amount):
        if amount <= 0:
            print("Ошибка: количество должно быть положительным.")
            return
        self.__balance += amount
        print(f"Пополнение: ${amount}. Баланс: ${self.__balance}")
    def withdraw(self, amount):
        if amount <= 0:
            print("Ошибка: количество должно быть положительным.")
            return
        if amount > self.__balance:
            print(f"Ошибка: на счете меньше. Баланс: ${self.__balance}")
            return
        self.__balance -= amount
        print(f"Снятие: ${amount}. Баланс: ${self.__balance}")
    def get_balance(self):
        return self.__balance
if __name__ == "__main__":
    account = BankAccount(1000)
    print(f"Начальный баланс: ${account.get_balance()}")
    account.deposit(500)
    account.withdraw(200)
    account.withdraw(2000)
    print(f"Конечный баланс: ${account.get_balance()}")
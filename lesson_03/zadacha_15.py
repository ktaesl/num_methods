
from decimal import Decimal, getcontext

getcontext().prec = 28
n = 10**6
amount = 0.01
balance_float = 0.0
balance_decimal = Decimal("0.00")
decimal_amount = Decimal("0.01")
balance_int = 0
balance_int_rubles = balance_int / 100
correct_balance = Decimal("10000.00")
difference_float = abs(Decimal(str(balance_float)) - correct_balance)
difference_decimal = abs(balance_decimal - correct_balance)
difference_int = abs(Decimal(balance_int) / Decimal(100) - correct_balance)
percent_float = difference_float / correct_balance * 100
percent_decimal = difference_decimal / correct_balance * 100
percent_int = difference_int / correct_balance * 100

for i in range(n):
    balance_float += amount

for i in range(n):
    balance_decimal += decimal_amount

for i in range(n):
    balance_int += 1

print(f"Количество начислений: {n}")
print(f"Сумма одного начисления: {amount} руб.")
print(f"Правильная сумма: {correct_balance} руб.")

print("\n1. FLOAT")
print(f"Баланс: {balance_float:.12f} руб.")
print(f"Расхождение: {difference_float} руб.")
print(f"Расхождение в процентах: {percent_float:.12e} %")

print("\n2. DECIMAL")
print(f"Баланс: {balance_decimal} руб.")
print(f"Расхождение: {difference_decimal} руб.")
print(f"Расхождение в процентах: {percent_decimal} %")

print("\n3. INT (копейки)")
print(f"Баланс: {balance_int} коп.")
print(f"Баланс: {balance_int_rubles:.2f} руб.")
print(f"Расхождение: {difference_int} руб.")
print(f"Расхождение в процентах: {percent_int} %")

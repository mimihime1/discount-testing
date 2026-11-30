import sys

# Пороги суммы заказа, руб.
SMALL_ORDER_SUM = 100
MEDIUM_ORDER_SUM = 500
LARGE_ORDER_SUM = 1000

# Размер скидки, %
NO_DISCOUNT = 0
SMALL_DISCOUNT = 5
MEDIUM_DISCOUNT = 10
LARGE_DISCOUNT = 15
PERCENT = 100

price_text = input("Введите цену: ")
count_text = input("Введите количество: ")
try:
    price = float(price_text.replace(",", "."))
    count = int(count_text)
except ValueError:
    print("Ошибка: введите число.")
    sys.exit(1)
if price <= 0 or count <= 0:
    print("Ошибка: цена и количество должны быть положительными числами.")
    sys.exit(1)
total = price * count
if total >= LARGE_ORDER_SUM:
    disc = LARGE_DISCOUNT
elif total >= MEDIUM_ORDER_SUM:
    disc = MEDIUM_DISCOUNT
elif total >= SMALL_ORDER_SUM:
    disc = SMALL_DISCOUNT
else:
    disc = NO_DISCOUNT
total2 = total - total * disc / PERCENT
print("Сумма со скидкой:", total2)

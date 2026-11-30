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
quantity_text = input("Введите количество: ")
try:
    price = float(price_text.replace(",", "."))
    quantity = int(quantity_text)
except ValueError:
    print("Ошибка: введите число.")
    sys.exit(1)
if price <= 0 or quantity <= 0:
    print("Ошибка: цена и количество должны быть положительными числами.")
    sys.exit(1)
order_sum = price * quantity
if order_sum >= LARGE_ORDER_SUM:
    discount_percent = LARGE_DISCOUNT
elif order_sum >= MEDIUM_ORDER_SUM:
    discount_percent = MEDIUM_DISCOUNT
elif order_sum >= SMALL_ORDER_SUM:
    discount_percent = SMALL_DISCOUNT
else:
    discount_percent = NO_DISCOUNT
final_sum = order_sum - order_sum * discount_percent / PERCENT
print(f"Сумма заказа: {order_sum:.2f}")
print(f"Скидка: {discount_percent}%")
print(f"Сумма со скидкой: {final_sum:.2f}")

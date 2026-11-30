import sys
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
if total >= 1000:
    disc = 15
elif total >= 500:
    disc = 10
elif total >= 100:
    disc = 5
else:
    disc = 0
total2 = total - total * disc / 100
print("Сумма со скидкой:", total2)

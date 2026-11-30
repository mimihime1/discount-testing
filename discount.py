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
if price >= 1000:
    disc = 15
if price >= 500 and price < 1000:
    disc = 10
if price >= 100 and price < 500:
    disc = 5
if price < 100:
    disc = 0
total = price * count
total2 = total - total * disc / 100
print("Сумма со скидкой:", total2)

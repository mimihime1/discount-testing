"""Калькулятор скидок.

Запрашивает цену товара и количество, считает сумму заказа и применяет
скидку, которая зависит от суммы заказа:
    до 100 руб.        — 0 %;
    от 100 до 499.99   — 5 %;
    от 500 до 999.99   — 10 %;
    от 1000 и выше     — 15 %.
Цена и количество должны быть положительными числами, иначе выводится
сообщение об ошибке и сумма не считается. Результат — с двумя знаками
после запятой.
"""
import math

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

ERROR_MESSAGE = "Ошибка: цена и количество должны быть положительными числами."


def parse_positive(text, number_type):
    """Преобразует строку в положительное число типа number_type.

    Допускается запятая как десятичный разделитель. Возвращает число
    или None, если строка не является конечным положительным числом.
    """
    try:
        value = number_type(text.strip().replace(",", "."))
    except ValueError:
        return None
    if not math.isfinite(value) or value <= 0:
        return None
    return value


def get_discount_percent(order_sum):
    """Возвращает размер скидки в процентах для суммы заказа."""
    if order_sum >= LARGE_ORDER_SUM:
        return LARGE_DISCOUNT
    elif order_sum >= MEDIUM_ORDER_SUM:
        return MEDIUM_DISCOUNT
    elif order_sum >= SMALL_ORDER_SUM:
        return SMALL_DISCOUNT
    else:
        return NO_DISCOUNT


def apply_discount(order_sum, discount_percent):
    """Возвращает сумму заказа с учётом скидки discount_percent (%)."""
    return order_sum - order_sum * discount_percent / PERCENT


def main():
    """Точка входа: ввод данных, проверка, расчёт и вывод результата."""
    price = parse_positive(input("Введите цену: "), float)
    quantity = parse_positive(input("Введите количество: "), int)
    if price is None or quantity is None:
        print(ERROR_MESSAGE)
        return
    order_sum = price * quantity
    discount_percent = get_discount_percent(order_sum)
    final_sum = apply_discount(order_sum, discount_percent)
    print(f"Сумма заказа: {order_sum:.2f}")
    print(f"Скидка: {discount_percent}%")
    print(f"Сумма со скидкой: {final_sum:.2f}")


if __name__ == "__main__":
    main()

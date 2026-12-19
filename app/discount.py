import os


def final_price(amount: int) -> int:
    # Сумма заказа должна быть больше нуля.
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    # От 5000 рублей включительно действует скидка 5 %.
    if amount >= 5000:
        # Целочисленное деление отбрасывает копейки.
        return amount * 95 // 100
    return amount

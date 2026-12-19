import pytest

from app.discount import final_price


# Проверяем суммы ниже порога, на границе и выше неё.
@pytest.mark.parametrize(
    "amount, expected",
    [
        (1000, 1000),
        (4999, 4999),
        (5000, 4750),
        (5001, 4750),  # Округляем 4750,95 рубля вниз.
    ],
)
def test_final_price(amount, expected):
    assert final_price(amount) == expected


# Для нулевой и отрицательной суммы ожидаем исключение.
@pytest.mark.parametrize("amount", [0, -1])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        final_price(amount)

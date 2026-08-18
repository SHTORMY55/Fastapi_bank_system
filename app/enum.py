from enum import StrEnum, auto


# Перечисление доступных валют в системе
class CurrencyEnum(StrEnum):
    RUB = auto()  # Российский рубль
    USD = auto()  # Доллар США
    EUR = auto()  # Евро

# Перечисление типов операций с деньгами
class OperationType(StrEnum):
    EXPENSE = auto()  # Расход (трата денег)
    INCOME = auto()  # Доход (пополнение)
    TRANSFER = auto()  # Перевод между кошельками
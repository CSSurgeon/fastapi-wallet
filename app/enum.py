from enum import StrEnum, auto 

class CurrencyEnum(StrEnum):
    UZS = auto()
    USD = auto()
    EUR = auto()
    
class OperationType(StrEnum):
    EXPENSE = auto()
    INCOME = auto()
    TRANSFER = auto()

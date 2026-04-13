from dataclasses import dataclass
from .exceptions import NegativeValueException, NotComparisonException
from .currency import Currency

@dataclass
class Money:
    value: int
    currency: Currency
    
    def __add__(self, other):
        if self.currency == other.currency:
            return Money(self.value + other.value, self.currency)
        raise NotComparisonException()
    
    def __sub__(self, other):
        if self.currency == other.currency:
            return Money(self.value - other.value, self.currency)
        raise NotComparisonException()
    
    
class Wallet:
    def __init__(self, money: Money) -> None:
        self.currencies = {
            money.currency: money
        }
        
    def __getitem__(self, key):
        if key in self.currencies:
            return self.currencies[key]
        return Money(0, currency=key)
    
    def __delitem__(self, key):
        if key in self.currencies:
            del self.currencies[key]
            
    def __len__(self):
        return len(self.currencies)
    
    def __contains__(self, key):
        return key in self.currencies

    def add(self, money):
        current = self[money.currency]
        new_money = current + money
        self.currencies[money.currency] = new_money
        return self
    
    def sub(self, money):
        current = self[money.currency]
        if current.value < money.value:
            raise NegativeValueException()
        new_money = current - money
        self.currencies[money.currency] = new_money
        return self

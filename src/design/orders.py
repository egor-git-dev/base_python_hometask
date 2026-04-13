from dataclasses import dataclass
from typing import Protocol
from enum import Enum, auto

class Client(Enum):
    ONE_TIME_CUSTOMER = auto()
    REGULAR_CUSTOMER = auto()


@dataclass
class Order:
    """There is no need to describe anything here."""
    amount: float
    client_type: Client
    available_discounts: list[str]

class Discount(Protocol):
    def calculate_discount(self, order: Order) -> float:
        ...

class FixedDiscount(Discount):
    def calculate_discount(self, order: Order) -> float:
        ...
        
class PercentageDiscount(Discount):
    def calculate_discount(self, order: Order) -> float:
        ...
        
class LoyaltyDiscount(Discount):
    def calculate_discount(self, order: Order) -> float:
        ...
        
class DiscountSelector:
    def select_discounts(self, order: Order) -> list[Discount]:
        ...
        
class DiscountApplier:
    def apply_discounts(self, order: Order, discounts: list[Discount]) -> float:
        ...

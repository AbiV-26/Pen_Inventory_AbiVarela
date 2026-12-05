"""Pen types and their inventory display formats."""

from abc import ABC, abstractmethod
from decimal import Decimal


class Pen(ABC):
    def __init__(self, pen_id: int, brand: str, model: str,
                 price: Decimal, quantity: int):
        self.id = pen_id
        self.brand = brand
        self.model = model
        self.price = price
        self.quantity = quantity

    def _format_details(self, pen_type: str) -> str:
        price = format(self.price, "f")
        whole, _, fraction = price.partition(".")
        price = f"{whole}.{fraction.ljust(2, '0')}"
        return (f"ID {self.id} | {self.brand} {self.model} | {pen_type} | "
                f"Price: ${price} | Quantity: {self.quantity}")

    @abstractmethod
    def GetDetails(self) -> str:
        """Return the complete inventory listing for this pen."""


class FountainPen(Pen):
    def __init__(self, pen_id: int, brand: str, model: str,
                 price: Decimal, quantity: int, nib_size: str):
        super().__init__(pen_id, brand, model, price, quantity)
        self.nib_size = nib_size

    def GetDetails(self) -> str:
        return f"{self._format_details('Fountain pen')} | Nib: {self.nib_size}"


class BallpointPen(Pen):
    def GetDetails(self) -> str:
        return self._format_details("Ballpoint pen")
"""Session inventory, ID assignment, and stock operations."""

from decimal import Decimal

from pens import BallpointPen, FountainPen, Pen


class Inventory:
    LOW_STOCK_THRESHOLD = 3

    def __init__(self):
        self._pens: dict[int, Pen] = {}
        self._next_id = 1

    def AddPen(self, pen_type: str, brand: str, model: str,
               price: Decimal, quantity: int, nib_size: str = "") -> Pen:
        brand, model = brand.strip(), model.strip()
        if not brand or not model:
            raise ValueError("Brand and model are required.")
        if not price.is_finite() or price < 0:
            raise ValueError("Price must be finite and nonnegative.")
        if type(quantity) is not int or quantity < 0:
            raise ValueError("Quantity must be a nonnegative whole number.")

        if pen_type == "fountain" and nib_size in ("Fine", "Medium"):
            pen = FountainPen(self._next_id, brand, model, price, quantity, nib_size)
        elif pen_type == "ballpoint" and not nib_size:
            pen = BallpointPen(self._next_id, brand, model, price, quantity)
        else:
            raise ValueError("Invalid pen type or nib size.")

        self._pens[pen.id] = pen
        self._next_id += 1
        return pen

    def GetAllPens(self) -> list[Pen]:
        return list(self._pens.values())

    def FindPen(self, pen_id: int) -> Pen | None:
        return self._pens.get(pen_id)

    def UpdateQuantity(self, pen_id: int, quantity: int) -> bool:
        pen = self.FindPen(pen_id)
        if pen is None or type(quantity) is not int or quantity < 0:
            return False
        pen.quantity = quantity
        return True

    def GetLowStock(self) -> list[Pen]:
        return [pen for pen in self._pens.values()
                if pen.quantity < self.LOW_STOCK_THRESHOLD]
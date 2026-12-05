"""Console entry point for Abi Varela's Pen Inventory System."""

from decimal import Decimal
import re

from inventory import Inventory


MENU = """
Pen Inventory System
1. Add a Pen
2. View Inventory
3. Update Stock
4. Check Low Stock
5. Exit
"""


def read_choice(prompt: str, choices: dict[str, str], error: str) -> str:
    while True:
        answer = input(prompt).strip().lower()
        if answer in choices:
            return choices[answer]
        print(error)


def read_required(prompt: str, field: str) -> str:
    while True:
        answer = input(prompt).strip()
        if answer:
            return answer
        print(f"{field} cannot be blank.")


def read_price() -> Decimal:
    while True:
        answer = input("Price (USD, e.g. 4.50): ").strip()
        if re.fullmatch(r"\+?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", answer):
            return Decimal(answer)
        print("Enter a nonnegative price such as 4.50 or 0.")


def parse_whole_number(value: str) -> int | None:
    value = value.strip()
    if re.fullmatch(r"\+?[0-9]+", value):
        try:
            return int(value)
        except ValueError:
            pass  # Python can reject unusually long integer strings.
    return None


def read_quantity(prompt: str) -> int:
    while True:
        quantity = parse_whole_number(input(prompt))
        if quantity is not None:
            return quantity
        print("Enter a whole number of zero or more, such as 0 or 5.")


def add_pen(inventory: Inventory) -> None:
    pen_type = read_choice(
        "Pen type (1. Fountain pen, 2. Ballpoint pen): ",
        {"1": "fountain", "fountain": "fountain", "fountain pen": "fountain",
         "2": "ballpoint", "ballpoint": "ballpoint", "ballpoint pen": "ballpoint"},
        "Choose Fountain Pen (1) or Ballpoint Pen (2).",
    )
    brand = read_required("Brand: ", "Brand")
    model = read_required("Model: ", "Model")
    price = read_price()
    quantity = read_quantity("Starting quantity: ")
    nib_size = ""
    if pen_type == "fountain":
        nib_size = read_choice(
            "Nib size (1. Fine, 2. Medium): ",
            {"1": "Fine", "fine": "Fine", "2": "Medium", "medium": "Medium"},
            "Choose Fine (1) or Medium (2).",
        )

    pen = inventory.AddPen(pen_type, brand, model, price, quantity, nib_size)
    print(f"Pen added. New ID: {pen.id}")


def view_inventory(inventory: Inventory) -> None:
    pens = inventory.GetAllPens()
    if not pens:
        print("No pens have been added.")
        return

    for pen in pens:
        print(pen.GetDetails())


def update_stock(inventory: Inventory) -> None:
    if not inventory.GetAllPens():
        print("No pens to update.")
        return

    pen_id = parse_whole_number(input("Pen ID: "))
    pen = inventory.FindPen(pen_id) if pen_id is not None else None
    if pen is None:
        print("Invalid or unknown pen ID.")
        return

    print(f"Current quantity for {pen.brand} {pen.model}: {pen.quantity}")
    quantity = read_quantity("New total quantity: ")
    if inventory.UpdateQuantity(pen.id, quantity):
        print(f"Updated ID {pen.id}. Quantity: {quantity}")


def check_low_stock(inventory: Inventory) -> None:
    if not inventory.GetAllPens():
        print("Inventory is empty.")
        return

    pens = inventory.GetLowStock()
    if not pens:
        print("No pens are low in stock.")
        return

    for pen in pens:
        print(f"ID {pen.id} | {pen.brand} {pen.model} | Quantity: {pen.quantity}")


def main() -> None:
    inventory = Inventory()
    actions = {
        "1": add_pen,
        "2": view_inventory,
        "3": update_stock,
        "4": check_low_stock,
    }

    try:
        while True:
            print(MENU)
            choice = input("Choose an option (1–5): ").strip()
            if choice == "5":
                break
            if choice in actions:
                actions[choice](inventory)
            else:
                print("Choose a menu option from 1 to 5.")
    except (EOFError, KeyboardInterrupt):
        print()

    print("Session ended. Goodbye!")


if __name__ == "__main__":
    main()

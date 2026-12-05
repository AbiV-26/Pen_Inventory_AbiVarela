# Pen_Inventory_AbiVarela
A console application for tracking fountain pens and ballpoint pens at a small stationery shop. One staff member uses the application at a time. The inventory starts empty, and all entries are discarded when the session ends.


## Run the program

Requires Python 3.10 or newer. No packages, internet connection, database, or setup files are required.

1. Extract the ZIP archive.
2. Open a terminal in the extracted project folder, where `main.py` is located.
3. Run `python3 main.py` on macOS or Linux, or `py -3 main.py` on Windows. If your computer uses `python` for Python 3, run `python main.py`.

To check that the source compiles, run `python3 -m py_compile main.py inventory.py pens.py` from the same folder. On Windows, use `py -3` in place of `python3`.

## Operate the program

| Option | What to do |
| --- | --- |
| 1. Add a Pen | Choose a pen type, then enter the brand, model, price in USD, and starting quantity. For fountain pens, choose a fine or medium nib. The app displays the assigned ID. |
| 2. View Inventory | View each entry's ID, brand, model, type, price, and quantity. Fountain pen entries also show their nib size. |
| 3. Update Stock | Enter the pen ID, then enter the new total quantity. For example, after selling two pens from a stock of five, enter `3`. |
| 4. Check Low Stock | View entries with quantities of zero, one, or two. A quantity of three is above the low-stock cutoff. |
| 5. Exit | End the session. The next session starts with an empty inventory and IDs restart at 1. |

Type prices as plain decimal amounts such as `4.50`. Enter quantities as whole numbers zero or higher. Invalid values during entry or quantity updates prompt you to try again. An invalid or unknown pen ID returns you to the menu.

## Quick demonstration

1. Add a fountain pen called Pilot Metropolitan at `19.95` with `2` units and a Fine nib. It receives ID `1`.
2. Add a ballpoint pen called BIC Cristal at `0.75` with `3` units. It receives ID `2`.
3. Choose **View Inventory**. Both entries appear, and the fountain pen shows its nib.
4. Choose **Check Low Stock**. Only ID `1` appears.
5. Choose **Update Stock** and set ID `2` to `0`. Check low stock again. Both entries now appear.
6. Exit and reopen the app. Choose **View Inventory** to confirm that the new session starts empty.

## Source files

- `main.py` provides the menu, prompts, input validation, and output.
- `inventory.py` owns the pen entries, assigns IDs, finds entries, updates quantities, and handles low-stock filtering.
- `pens.py` defines the abstract `Pen` class and the `FountainPen` and `BallpointPen` subclasses. Each subclass overrides `GetDetails()`.

The class names and main operations follow the milestone UML. `Inventory.AddPen()` accepts validated pen fields and creates the appropriate subclass internally so that only the inventory assigns IDs and owns its pen entries.
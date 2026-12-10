"""Command-line menu for the Business Management System."""

from services.business_system import BusinessSystem

MENU = """
BUSINESS MANAGEMENT SYSTEM
MAIN MENU

1. Customer management
2. Product management
3. Inventory management
4. Record a sale
5. Business reports
6. Save application data
0. Exit application
"""


def main():
    system = BusinessSystem("storage")
    while True:
        print(MENU)
        choice = input("Select an option to continue: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        # TODO: handle options 1 to 6 by calling methods on system.
        # Catch ValueError and show the message instead of crashing.
        print("That option is not built yet.")


if __name__ == "__main__":
    main()

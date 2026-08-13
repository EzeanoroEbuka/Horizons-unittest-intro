import sys

from src.fuel_attendant import FuelAttendant
from src.dispenser import Dispenser


def collect_fuel_input(price=None, quantity=None):
    fuel_type = input("Enter Fuel Type: ")

    if price is None:
        price = float(input("Enter Price: "))

    if quantity is None:
        quantity = int(input("Enter Quantity: "))

    return fuel_type, price, quantity




def create_system(attendant_name):
    print(f"Welcome {attendant_name} ")

    menu = """
            1. Add Fuel
            2. Restock Fuel
            3. Dispense Fuel
            4. Update Fuel Price
            5. Show Fuel
            6. Show Transaction
            7. Show Workers
            0.Exit

    """

    dispenser = Dispenser()

    attendant = FuelAttendant(attendant_name, dispenser)

    attendant.add_attendant_name(attendant_name)


    while (True):
        print(menu)
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                fuel_type, price, quantity = collect_fuel_input()
                attendant.add_fuel(fuel_type, price, quantity)
                print(f"{fuel_type} Added Successfully")

            case "2":
                fuel_type, _, quantity = collect_fuel_input(price=1)
                attendant.restock_fuel(fuel_type, quantity)

            case "3":
                by_amount = input("Are you buying by Liter. Yes or No? ")
                if by_amount.lower() == "yes":
                    fuel_type, _, quantity = collect_fuel_input(price=1)
                    attendant.dispense_fuel(fuel_type, liter=quantity)
                    print(f"{fuel_type} Dispensed Successfully")

                elif by_amount.lower() == "no":
                    fuel_type, price, _ = collect_fuel_input(quantity=1)
                    attendant.dispense_fuel(fuel_type, amount=price)
                    print(f"{fuel_type} Dispensed Successfully")
                else:
                    print("Sorry, I think You are Confused")

            case "4":
                fuel_type,price,_ = collect_fuel_input(quantity=1)
                attendant.update_fuel_price(fuel_type, price)
                print(f"{fuel_type} Price Updated Successfully")

            case "5":
                print(attendant.show_available_fuel())


            case "6":
                transaction = attendant.show_transaction()
                print(transaction)

            case "7":
                print(attendant.show_attendees())

            case "0":
                print("Thank You for using this application")
                break


def main():
    print(" Welcome to A-Z Fuel and Gas")

    welcome_menu = """

            1. Register Attendant
            0. Exit

    """

    print(welcome_menu)
    option = input("Enter your choice: ")

    if option == "1":
        name = input("Enter Attendant Name: ")
        create_system(name)

    elif option == "0":
        print("Thank You for using this application")
        sys.exit()







if __name__ == "__main__":
    main()


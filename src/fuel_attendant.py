
class FuelAttendant:

    def __init__(self, name,dispenser  =  None ):
        self.name = name
        self.dispenser = dispenser


    @staticmethod
    def add_attendant_name(attendant_name):
       with open("attendant.txt", "a+") as file:
            file.seek(0)
            names = file.readlines()
            for name in names:
                if attendant_name in name:
                    raise ValueError("Attendant Name already exists")

            file.write(f"->  {attendant_name} \n")




    def set_dispenser(self, dispenser):
        self.dispenser = dispenser

    def add_fuel(self, type, price, quantity):
        if self.dispenser is None:
            raise ValueError("No dispenser defined Yet")

        self.dispenser.create_fuel(type, price, quantity)



    @staticmethod
    def log_transaction(type, liter, amount):
        with open("transaction.txt", "a") as file:
            file.write(f"{type} || {liter} || {amount}\n")


    def dispense_fuel(self, type, liter = None, amount = None):
        if liter is not None:
            amount = self.dispenser.dispense_by_liter(type, liter)
            self.log_transaction(type, liter, amount)

        elif amount is not None:
            liter = self.dispenser.dispense_by_amount(type, amount)
            self.log_transaction(type, liter, amount)

        else:
            raise ValueError("No Amount or Liter Provided")


    def  restock_fuel(self,type, quantity):
        self.dispenser.restock_fuel(type, quantity)


    def update_fuel_price(self, type, price):
        self.dispenser.update_fuel_price(type, price)



    def show_available_fuel(self):
       return self.dispenser.get_available_fuel_types()

    @staticmethod
    def show_attendees():
        with open("attendant.txt", "a+") as file:
            file.seek(0)
            return file.read()

    @staticmethod
    def show_transaction():
        with open("transaction.txt", "a+") as file:
            file.seek(0)
            return file.read()








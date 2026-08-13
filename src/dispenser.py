
from src.fuel import Fuel


class Dispenser:
    def __init__(self):
        self._fuels = {}
        self.populate_fuels()
        self._number_of_fuel = len(self._fuels)



    def populate_fuels(self):
        with open("fuels.txt", "a+") as fuel_file:
            fuel_file.seek(0)
            fuels = fuel_file.readlines()
            print(fuels)
            for fuel in fuels:
                fuel_list  = fuel.split(",")
                self._fuels[fuel_list[0]] = Fuel(fuel_list[0],float(fuel_list[1]),int(fuel_list[2]))




    def get_number_of_fuel(self):
        return self._number_of_fuel
    
    
    def validate_fuel_type(self, fuel_type):
        if fuel_type not in self._fuels:
            raise ValueError("Fuel fuel not valid")

    def get_fuel(self, fuel_type):
        self.validate_fuel_type(fuel_type)
        return self._fuels.get(fuel_type)


    def create_fuel(self, fuel_type, price, quantity =  50.0):

        with open("fuels.txt", "a+") as fuel_file:
            fuel_file.write(f"{fuel_type}, {str(price)}, {int(quantity)}\n")

        new_fuel = Fuel(fuel_type, price, quantity)
        self._fuels[fuel_type] = new_fuel
        self._number_of_fuel +=1
        return new_fuel


    def get_available_fuel_types(self):
        return [fuel for fuel in self._fuels]


    def update_fuel_price(self, fuel_type, price):
        fuel =  self.get_fuel(fuel_type)
        fuel.set_price(price)
        return fuel


    def restock_fuel(self, fuel_type, quantity):
        fuel = self.get_fuel(fuel_type)
        current_quantity = fuel.get_quantity()
        fuel.set_quantity(quantity + current_quantity)

        return fuel

    def dispense_by_liter(self, fuel_type, liter):
        fuel = self.get_fuel(fuel_type)
        fuel.reduce_quantity_by(liter)

        amount  =  liter * fuel.get_price()
        return amount





    def dispense_by_amount(self,fuel_type, amount):
        fuel = self.get_fuel(fuel_type)
        liter = amount / fuel.get_price()
        fuel.reduce_quantity_by(liter)

        return liter


        




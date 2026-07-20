from poetry.console.commands import self

from src.fuel import Fuel


class Dispenser:
    def __init__(self):
        self._number_of_fuel = 0
        self._fuels = {}

    def get_number_of_fuel(self):
        return self._number_of_fuel

    def get_fuel(self, type):
        return self._fuels[type]


    def create_fuel(self, type, price, quantity =  50.0):
        new_fuel = Fuel(type, price, quantity)
        self._fuels[type] = new_fuel

        self._number_of_fuel +=1
        return new_fuel

    def get_available_types(self):
        return [fuel for fuel in self._fuels]

    def update_fuel_price(self, type, price):
        fuel =  self.get_fuel(type)
        fuel.set_price(price)
        return fuel

    def restock_fuel(self, type, quantity):
        fuel = self.get_fuel(type)
        current_quantity = fuel.get_quantity()
        fuel.set_quantity(quantity + current_quantity)

        return fuel

    def dispense_by_liter(self, type, liter):
        fuel = self.get_fuel(type)
        fuel.reduce_quantity_by(liter)

        amount  =  liter * fuel.get_price()
        return amount









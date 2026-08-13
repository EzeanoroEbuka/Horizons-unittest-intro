
import pytest
from src.dispenser import Dispenser


class TestDispenser:

    @pytest.fixture
    def dispenser(self):
        return Dispenser()

    def test_that_dispenser_has_no_fuel(self, dispenser):
        assert dispenser.get_number_of_fuel() == 0


    def test_thatFuel_isAddedToDispenser(self, dispenser):

        assert dispenser.get_number_of_fuel() == 0
        fuel = dispenser.create_fuel("Petrol", 500.0)
        assert dispenser.get_number_of_fuel() == 1
        assert fuel.get_fuel_type() == "Petrol"



    def test_thatAvailableFuels_areRetrieved(self,dispenser):

        assert dispenser.get_number_of_fuel() == 0

        dispenser.create_fuel("Petrol", 500.0)

        dispenser.create_fuel("Gas", 300.0)

        assert  dispenser.get_number_of_fuel() == 2
        assert dispenser.get_available_types() == ["Petrol","Gas"]


    def test_thatDispenser_CanUpdateFuelPrice(self,dispenser):
        fuel = dispenser.create_fuel("Petrol", 500.0)
        fuel_two = dispenser.create_fuel("Gas", 300.0)

        assert dispenser.get_number_of_fuel() == 2
        assert fuel.get_price() ==  500.0
        assert fuel_two.get_price() == 300.0

        fuel = dispenser.update_fuel_price("Petrol", 750.0)
        fuel_two = dispenser.update_fuel_price("Gas", 550.0)

        assert fuel.get_price() == 750.0
        assert fuel_two.get_price() == 550.0


    def test_thatFuel_is_restocked(self,dispenser):

        fuel = dispenser.create_fuel("Petrol", 500.0)
        fuel_two = dispenser.create_fuel("Gas", 300.0)

        assert fuel.get_quantity() ==  50.0
        assert fuel_two.get_quantity() == 50.0

        fuel = dispenser.restock_fuel("Petrol", 65.0)
        fuel_two = dispenser.restock_fuel("Gas", 300.0)

        assert fuel.get_quantity() == 115.0
        assert fuel_two.get_quantity() == 350.0




    def test_thatDispenserCan_dispenseByLiter(self,dispenser):
        dispenser.create_fuel("Petrol", 500.0)

        assert dispenser.get_number_of_fuel() == 1
        amount  = dispenser.dispense_by_liter("Petrol", 10.0)
        fuel = dispenser.get_fuel("Petrol")

        assert fuel.get_quantity() == 40.0
        assert amount == 5000.0

    def test_thatDispenserCannotDispense_aboveAvailableLiter_dispenseByLiter(self,dispenser):
        dispenser.create_fuel("Petrol", 500.0)

        assert dispenser.get_number_of_fuel() == 1

        with pytest.raises(ValueError):
            dispenser.dispense_by_liter("Petrol", 55.0)


    def test_thatDispenserCan_DispenseByFuelAmount(self, dispenser):
        dispenser.create_fuel("Petrol", 500.0)
        dispenser.create_fuel("Gasoline", 200.0)

        assert dispenser.get_number_of_fuel() == 2
        liter =  dispenser.dispense_by_amount("Petrol", 2000)
        liter_two =  dispenser.dispense_by_amount("Gasoline", 1000)

        assert liter == 4.0
        assert liter_two == 5.0


        
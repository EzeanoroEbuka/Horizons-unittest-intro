import pytest
from more_itertools.recipes import quantify

from src.fuel import Fuel


class TestFuel:

    def test_thatFuelIsCreated_QuantityIs_50(self):
        fuel  =  Fuel("Petrol", 500.0)
        assert fuel.get_quantity() == 50.0
        assert fuel.get_price() == 500.0

    def test_thatFuelIsCreated_QuantityCannotBeBelow_50(self):
        # pytest.raises(ValueError, lambda: Fuel("Petrol", 500.0, 45.0) )
        with pytest.raises(ValueError):
            Fuel("Petrol", 500.0, 45.0)


    def test_thatFuelPrice_isNotBelow_100(self):
        with pytest.raises(ValueError):
            Fuel("Petrol", 90.0)

    def test_thatFuelPrice_isRetrieved(self):
        fuel = Fuel("Petrol", 100.0)
        assert fuel.get_fuel_type() == "Petrol"

    def test_fuel_quantity_can_be_reduced(self):
        fuel = Fuel("Petrol", 100.0)
        assert fuel.get_quantity() == 50.0

        fuel.reduce_quantity_by(12.0)

        assert fuel.get_quantity() == 38.0

    def test_that_quantity_shouldNotBe_reducedBelow_current_quantity(self):
        fuel = Fuel("Petrol", 100.0)
        assert fuel.get_quantity() == 50.0

        with pytest.raises(ValueError):
            fuel.reduce_quantity_by(51.0)
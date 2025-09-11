from tests import FakePhysicalDispenser
from vending_machine.cashier import Cashier
from vending_machine.dispenser import Dispenser


import pytest


class TestPricedDispenser:

    @pytest.fixture(autouse=True)
    def create_dispenser(self):
        self.fake_physical_dispenser = FakePhysicalDispenser()
        self.cashier = Cashier()
        self.dispenser = Dispenser(1, self.fake_physical_dispenser, self.cashier, 100)

    def test_dispenses_nothing_when_checkout_fails(self):
        self.dispenser.dispense()
        assert self.fake_physical_dispenser.released_can_at_dispenser == -1

    def test_dispenses_can_when_checkout_succeeds(self):
        self.cashier.receive(100)
        self.dispenser.dispense()
        assert self.fake_physical_dispenser.released_can_at_dispenser == 1
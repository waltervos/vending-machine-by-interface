from tests import FakePhysicalDispenser
from vending_machine.dispenser import Dispenser


import pytest


class TestDispenser:

    @pytest.fixture(autouse=True)
    def create_dispenser(self):
        self.fake_physical_dispenser = FakePhysicalDispenser()

    def test_dispenser_releases_a_can_at_the_dispenser(self):
        dispenser = Dispenser(1, self.fake_physical_dispenser)
        dispenser.dispense()
        assert self.fake_physical_dispenser.released_can_at_dispenser == 1
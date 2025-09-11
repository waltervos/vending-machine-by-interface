from tests import FakePhysicalButton
from vending_machine.button_broker import ButtonBroker, ButtonState


import pytest


class TestButtonBroker:
    dispense_count = 0

    @pytest.fixture(autouse=True)
    def create_button(self):
        self.fake_physical_button = FakePhysicalButton()
        self.button = ButtonBroker(self.fake_physical_button, callback=self.dispense)
        self.button.tick()

    def dispense(self):
        self.dispense_count += 1

    def press_fake_physical_button(self):
        self.fake_physical_button.press()
        self.button.tick()

    def release_fake_physical_button(self):  # vergeet je live share niet uit te zetten
        self.fake_physical_button.state = ButtonState.UP
        self.button.tick()

    # lib - button - dispenser

    def test_when_button_is_up_it_does_not_dispense(self):
        assert self.dispense_count == 0

    def test_when_button_is_down_after_being_up_it_dispenses(self):
        self.press_fake_physical_button()
        assert self.dispense_count == 1

    def test_when_button_stays_down_it_does_not_dispense(self):
        self.press_fake_physical_button()
        self.button.tick()  # stays down
        self.button.tick()  # and longer
        assert self.dispense_count == 1

    def test_when_button_is_pressed_twice_it_dispenses_twice(self):
        self.press_fake_physical_button()
        self.release_fake_physical_button()
        self.press_fake_physical_button()
        assert self.dispense_count == 2
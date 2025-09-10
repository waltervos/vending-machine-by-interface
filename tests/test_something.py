
# Domain
from enum import IntEnum
from typing import Callable


class FriendlyCashier:
    def checkout(self, price):
        return True


class Dispenser:
    def __init__(self, id, physicaldispenser, cashier=FriendlyCashier(), price=-1):
        self._physicaldispenser = physicaldispenser
        self._id = id
        self._cashier = cashier
        self._price = price

    def dispense(self):
        if self._cashier.checkout(self._price):
            self._physicaldispenser.release(self._id)


class ButtonState(IntEnum):
    UP = 0
    DOWN = -1

class ButtonBroker:
    def __init__(self, physical_button, callback):
        self._callback = callback
        self._physical_button = physical_button
        self._previous_state = ButtonState.UP

    def _physical_button_is_pushed(self):
        return (
            self._physical_button.state == ButtonState.DOWN
            and self._previous_state == ButtonState.UP
        )

    def tick(self):
        if self._physical_button_is_pushed():
            self._callback()
        self._previous_state = self._physical_button.state

class Cashier:
    def __init__(self):
        self._amount_received = 0

    def checkout(self, price):
        if self._amount_received >= price:
            self._amount_received -= price
            return True
        return False

    def receive(self, amount):
        self._amount_received += amount


# Doubles
import pytest


class FakePhysicalDispenser:
    def __init__(self):
        self.released_can_at_dispenser = -1

    def release(self, number):
        self.released_can_at_dispenser = number


# Tests
class TestDispenser:

    @pytest.fixture(autouse=True)
    def create_dispenser(self):
        self.fake_physical_dispenser = FakePhysicalDispenser()

    def test_dispenser_releases_a_can_at_the_dispenser(self):
        dispenser = Dispenser(1, self.fake_physical_dispenser)
        dispenser.dispense()
        assert self.fake_physical_dispenser.released_can_at_dispenser == 1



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


class TestCashier:
    @pytest.fixture(autouse=True)
    def create_cashier(self):
        self.cashier = Cashier()

    def test_checkout_fails_when_attempting_to_checkout_twice_when_not_paying_enough(
        self,
    ):
        self.cashier.receive(100)
        self.cashier.checkout(100)
        assert not self.cashier.checkout(100)

    def test_checking_out_the_same_amount_twice_succeeds_when_paying_enough(self):
        self.cashier.receive(200)
        self.cashier.checkout(100)
        assert self.cashier.checkout(100)

    def test_checkout_succeeds_when_paying_in_two_instants(self):
        self.cashier.receive(50)
        self.cashier.receive(50)
        assert self.cashier.checkout(100)


class FakePhysicalButton:
    state = 0
    def press(self):
        self.state = ButtonState.DOWN


# _________      _______  Hoog = 0
#          |____|         Laag = -1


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
        
    def release_fake_physical_button(self):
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




# Task List
# + does not dispense is up
# + dispenses when button is down
# + does not dispense multiple times when button stays down
# + dispenses two times when down then up then down

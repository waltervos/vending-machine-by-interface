# Domain
from typing import Callable

from vending_machine.button_broker import ButtonState


# Doubles


class FakePhysicalDispenser:
    def __init__(self):
        self.released_can_at_dispenser = -1

    def release(self, number):
        self.released_can_at_dispenser = number


class FakePhysicalButton:
    state = ButtonState.UP

    def press(self):
        self.state = ButtonState.DOWN


# Tests







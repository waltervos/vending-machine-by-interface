
from enum import IntEnum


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
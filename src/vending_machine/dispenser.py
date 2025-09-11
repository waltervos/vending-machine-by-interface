from vending_machine.friendly_cashier import FriendlyCashier


class Dispenser:
    def __init__(self, id, physical_dispenser, cashier=FriendlyCashier(), price=-1):
        self._physicaldispenser = physical_dispenser
        self._id = id
        self._cashier = cashier
        self._price = price

    def dispense(self):
        if self._cashier.checkout(self._price):
            self._physicaldispenser.release(self._id)
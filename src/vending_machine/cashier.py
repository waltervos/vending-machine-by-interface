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
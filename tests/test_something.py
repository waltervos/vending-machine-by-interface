




# Domain
class FriendlyCashier:
    def checkout(self, price):
        return True


class Dispenser:
    def __init__(self, id, physicaldispenser, cashier = FriendlyCashier(), price = -1):
        self._physicaldispenser = physicaldispenser
        self._id = id
        self._cashier = cashier
        self._price = price

    def dispense(self):
        if self._cashier.checkout(self._price):
            self._physicaldispenser.release(self._id)
            

class Button:
    def __init__(self, physical_button, dispenser):
        self._dispenser = dispenser
        # self._physical_button = p

    def poll(self):
        self._dispenser.dispense()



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

    def test_checkout_fails_when_attempting_to_checkout_twice_when_not_paying_enough(self):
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


class TestButton:
    dispense_count = 0
    def dispense(self):
        self.dispense_count += 1
    
    # lib - button - dispenser

    def test_passes_to_deliver_when_button_goes_down(self):
        fake_physical_button = FakePhysicalButton()
        button = Button(fake_physical_button, self)
        fake_physical_button.state = -1
        button.poll()
        assert self.dispense_count == 1
from vending_machine.cashier import Cashier


import pytest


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
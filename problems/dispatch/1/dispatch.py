"""Decides which driver delivers which order.

A place is a pair such as (3, 5). The way from (3, 5) to (4, 7) takes three minutes,
because all streets go north to south or east to west.
"""


class Dispatch:
    def online(self, driver, place):
        """A driver starts working."""
        raise NotImplementedError

    def offline(self, driver):
        """A driver stops working."""
        raise NotImplementedError

    def order(self, id, restaurant, customer):
        """A customer ordered something. restaurant and customer are places."""
        raise NotImplementedError

    def offers(self):
        """Who we're asking to deliver what right now, such as {"Ana": "o1"}."""
        raise NotImplementedError

    def accept(self, driver):
        """The driver says yes to their offer."""
        raise NotImplementedError

    def delivered(self, driver):
        """The driver brought the order to the customer, and is there now."""
        raise NotImplementedError

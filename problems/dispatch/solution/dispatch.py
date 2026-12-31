"""Decides which driver delivers which order.

A place is a pair such as (3, 5). The way from (3, 5) to (4, 7) takes three minutes,
because all streets go north to south or east to west.
"""
import clock

SECONDS_TO_ANSWER = 60
MINUTES_BETWEEN_CUSTOMERS = 5


def minutes(start, end):
    return abs(start[0] - end[0]) + abs(start[1] - end[1])


class Driver:
    def __init__(self, place):
        self.place = place
        self.offer = None
        self.asked_at = None
        self.carrying = []
        self.on_the_way = False


class Order:
    def __init__(self, restaurant, customer):
        self.restaurant = restaurant
        self.customer = customer
        self.said_no = set()


class Dispatch:
    def __init__(self):
        self.drivers = {}
        self.orders = {}

    def online(self, driver, place):
        """A driver starts working."""
        if driver not in self.drivers:
            self.drivers[driver] = Driver(place)

    def offline(self, driver):
        """A driver stops working. Whatever they had goes to somebody else."""
        self.drivers.pop(driver, None)

    def order(self, id, restaurant, customer):
        """A customer ordered something. restaurant and customer are places."""
        self.orders[id] = Order(restaurant, customer)

    def offers(self):
        """Who we're asking to deliver what right now, such as {"Ana": "o1"}."""
        self.stop_waiting()
        taken = {id for driver in self.drivers.values() for id in [driver.offer, *driver.carrying]}
        for id, order in self.orders.items():
            if id not in taken:
                self.ask_someone(id, order)
        return {name: driver.offer for name, driver in self.drivers.items() if driver.offer}

    def stop_waiting(self):
        for name, driver in self.drivers.items():
            if driver.offer and clock.now() - driver.asked_at >= SECONDS_TO_ANSWER:
                self.decline(name)

    def ask_someone(self, id, order):
        if self.drivers.keys() <= order.said_no:
            order.said_no.clear()
        there = [name for name in self.drivers if name not in order.said_no and self.can_take_too(self.drivers[name], order)]
        free = [name for name in self.drivers if name not in order.said_no and self.is_free(self.drivers[name])]
        for names in (there, free):
            if names:
                driver = self.drivers[min(names, key=lambda name: minutes(self.drivers[name].place, order.restaurant))]
                driver.offer, driver.asked_at = id, clock.now()
                return

    def is_free(self, driver):
        return not driver.offer and not driver.carrying

    def can_take_too(self, driver, order):
        """A driver who's going to the same restaurant can take a second order, if the customers are close."""
        if driver.offer or driver.on_the_way or len(driver.carrying) != 1:
            return False
        first = self.orders[driver.carrying[0]]
        close = minutes(first.customer, order.customer) <= MINUTES_BETWEEN_CUSTOMERS
        return close and first.restaurant == order.restaurant

    def accept(self, driver):
        """The driver says yes to their offer."""
        self.offers()
        driver = self.drivers[driver]
        if not driver.offer:
            raise ValueError("There is no offer to accept")
        driver.carrying.append(driver.offer)
        driver.offer = None

    def decline(self, driver):
        """The driver says no to their offer."""
        offer, self.drivers[driver].offer = self.drivers[driver].offer, None
        if offer:
            self.orders[offer].said_no.add(driver)

    def picked_up(self, driver):
        """The driver has left the restaurant."""
        driver = self.drivers[driver]
        driver.on_the_way = True
        driver.offer = None

    def delivered(self, driver):
        """The driver brought an order to the customer, and is there now."""
        driver = self.drivers[driver]
        driver.place = self.orders.pop(driver.carrying.pop(0)).customer
        driver.on_the_way = bool(driver.carrying)

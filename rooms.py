from abc import ABC, abstractmethod

class Room(ABC):
    def __init__(self, number, price, capacity):
        self.number = number
        self.price = price
        self.capacity = capacity
        self.is_reserved = False

    def reserve(self):
        self.is_reserved = True

    @abstractmethod
    def type(self):
        pass


class StandardRoom(Room):
    def type(self):
        return "Standard"


class DeluxeRoom(Room):
    def __init__(self, number, price, capacity, breakfast=True):
        super().__init__(number, price, capacity)
        self.breakfast = breakfast

    def type(self):
        return "Deluxe"


class SuiteRoom(Room):
    def type(self):
        return "Suite"

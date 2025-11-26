class Guest:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class Reservation:
    def __init__(self, guest, room, nights):
        self.guest = guest
        self.room = room
        self.nights = nights
        self.total = room.price * nights


class ReservationManager:
    def __init__(self):
        self.reservations = []

    def add(self, reservation):
        self.reservations.append(reservation)

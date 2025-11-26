from flask import Flask, render_template, request, redirect
from rooms import StandardRoom, DeluxeRoom, SuiteRoom
from reservation_system import Guest, Reservation, ReservationManager

app = Flask(__name__)

rooms = [
    StandardRoom(101, 300000, 2),
    StandardRoom(102, 300000, 2),
    DeluxeRoom(201, 500000, 2),
    SuiteRoom(301, 900000, 4)
]

manager = ReservationManager()


@app.route("/")
def index():
    return render_template("index.html", title="Home")


@app.route("/rooms/<rtype>")
def rooms_by_type(rtype):
    if rtype == "standard":
        data = [r for r in rooms if r.type() == "Standard"]
        title = "Standard Rooms"
    elif rtype == "deluxe":
        data = [r for r in rooms if r.type() == "Deluxe"]
        title = "Deluxe Rooms"
    elif rtype == "suite":
        data = [r for r in rooms if r.type() == "Suite"]
        title = "Suite Rooms"
    else:
        return "Kategori tidak ditemukan", 404

    return render_template("rooms_by_type.html", rooms=data, title=title)


@app.route("/reserve/<int:number>", methods=["GET", "POST"])
def reserve(number):
    room = next((r for r in rooms if r.number == number), None)

    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        nights = int(request.form["nights"])

        guest = Guest(name, phone)
        reservation = Reservation(guest, room, nights)
        room.reserve()
        manager.add(reservation)

        return redirect(f"/receipt/{reservation.guest.name}")

    return render_template("reserve.html", room=room, title="Reservasi")


@app.route("/receipt/<name>")
def receipt(name):
    r = next((res for res in manager.reservations if res.guest.name == name), None)
    return render_template("receipt.html", r=r, title="Struk Reservasi")


if __name__ == "__main__":
    app.run(host="0.0.0.0")

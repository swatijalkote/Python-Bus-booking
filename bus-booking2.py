# ==========================================
#          BUS BOOKING SYSTEM
# ==========================================

# Bus details
buses = {
    "B101": {
        "route": "SATARA-PUNE",
        "time": "07:00 AM",
        "fare": 250,
        "seats": {i: "Available" for i in range(1, 11)}
    },

    "B102": {
        "route": "MUMBAI-NASHIK",
        "time": "08:30 AM",
        "fare": 450,
        "seats": {i: "Available" for i in range(1, 11)}
    }
}

# Store booking details
bookings = {}

# Booking ID counter
booking_counter = 1001


# ==========================================
# 1. VIEW BUSES
# ==========================================

def view_buses():

    print("\n" + "=" * 70)
    print("                         AVAILABLE BUSES")
    print("=" * 70)

    print("ID       ROUTE             TIME          FARE       SEATS")
    print("-" * 70)

    for bus_id, bus in buses.items():

        available_seats = 0

        for seat, status in bus["seats"].items():
            if status == "Available":
                available_seats += 1

        print(
            bus_id,
            "   ",
            bus["route"],
            "     ",
            bus["time"],
            "     ₹",
            bus["fare"],
            "      ",
            available_seats
        )

    print("-" * 70)


# ==========================================
# 2. VIEW AVAILABLE SEATS
# ==========================================

def view_seats():

    view_buses()

    journey_id = input("\nEnter Journey ID: ").upper()

    if journey_id not in buses:
        print("Invalid Journey ID!")
        return

    bus = buses[journey_id]

    print("\nBUS", journey_id)
    print()

    # Display seats
    for seat in range(1, 11, 2):

        seat1 = bus["seats"][seat]
        seat2 = bus["seats"][seat + 1]

        if seat1 == "Available":
            display1 = f"[{seat:02d}]"
        else:
            display1 = "[XX]"

        if seat2 == "Available":
            display2 = f"[{seat + 1:02d}]"
        else:
            display2 = "[XX]"

        print(display1, display2)

    print()

    print("Available:", end=" ")

    for seat, status in bus["seats"].items():
        if status == "Available":
            print(f"{seat:02d}", end=" ")

    print()

    print("Booked:   ", end=" ")

    for seat, status in bus["seats"].items():
        if status == "Booked":
            print(f"{seat:02d}", end=" ")

    print()


# ==========================================
# 3. FARE CALCULATION
# ==========================================

def calculate_fare(age, base_fare):

    if age < 12:
        fare = base_fare * 0.50

    elif age >= 60:
        fare = base_fare * 0.70

    else:
        fare = base_fare

    return fare


# ==========================================
# 4. BOOK TICKET
# ==========================================

def book_ticket():

    global booking_counter

    print("\n--- BOOK TICKET ---")

    name = input("Enter passenger name: ")

    try:
        age = int(input("Enter age: "))
    except ValueError:
        print("Please enter a valid age.")
        return

    view_buses()

    journey_id = input("\nEnter Journey ID: ").upper()

    # Check journey
    if journey_id not in buses:
        print("Invalid Journey ID!")
        return

    bus = buses[journey_id]

    # Show seats
    print("\nAvailable seats:")

    for seat, status in bus["seats"].items():

        if status == "Available":
            print(f"{seat:02d}", end=" ")

    print()

    try:
        seat_no = int(input("\nSelect seat: "))
    except ValueError:
        print("Please enter a valid seat number.")
        return

    # Check seat number
    if seat_no not in bus["seats"]:
        print("Invalid seat number!")
        return

    # Check whether seat is already booked
    if bus["seats"][seat_no] == "Booked":
        print("Sorry! This seat is already booked.")
        return

    print("\nProcessing booking...")

    # Calculate fare
    fare = calculate_fare(age, bus["fare"])

    # Create booking ID
    booking_id = "ST" + str(booking_counter)

    booking_counter += 1

    # Store booking
    bookings[booking_id] = {
        "name": name,
        "age": age,
        "journey": journey_id,
        "route": bus["route"],
        "seat": seat_no,
        "fare": fare,
        "status": "CONFIRMED"
    }

    # Mark seat as booked
    bus["seats"][seat_no] = "Booked"

    print("\nBooking successful!")

    # Booking confirmation
    print("\n" + "=" * 45)
    print("             BOOKING CONFIRMED")
    print("=" * 45)

    print("Booking ID :", booking_id)
    print("Passenger  :", name)
    print("Journey    :", journey_id)
    print("Route      :", bus["route"].replace("-", " → "))
    print("Seat       :", f"{seat_no:02d}")
    print("Fare       : ₹" + str(int(fare)))
    print("Status     : CONFIRMED")

    print("=" * 45)


# ==========================================
# 5. CANCEL TICKET
# ==========================================

def cancel_ticket():

    print("\n--- CANCEL TICKET ---")

    booking_id = input("Enter Booking ID: ").upper()

    # Check booking
    if booking_id not in bookings:
        print("Booking not found!")
        return

    booking = bookings[booking_id]

    # Check status
    if booking["status"] == "CANCELLED":
        print("This booking is already cancelled.")
        return

    print("\nBooking found.")
    print("Passenger:", booking["name"])
    print("Seat:", f"{booking['seat']:02d}")

    confirm = input("\nCancel booking? (yes/no): ").lower()

    if confirm == "yes":

        # Release seat
        journey_id = booking["journey"]
        seat_no = booking["seat"]

        buses[journey_id]["seats"][seat_no] = "Available"

        # Change booking status
        booking["status"] = "CANCELLED"

        print("\nBooking cancelled successfully!")
        print(f"Seat {seat_no:02d} is now available.")

    else:
        print("Cancellation stopped.")


# ==========================================
# 6. VIEW BOOKING
# ==========================================

def view_booking():

    print("\n--- VIEW BOOKING ---")

    booking_id = input("Enter Booking ID: ").upper()

    if booking_id not in bookings:
        print("Booking not found!")
        return

    booking = bookings[booking_id]

    print("\n" + "=" * 45)
    print("             BOOKING DETAILS")
    print("=" * 45)

    print("Booking ID :", booking_id)
    print("Passenger  :", booking["name"])
    print("Journey    :", booking["journey"])
    print("Route      :", booking["route"].replace("-", " → "))
    print("Seat       :", f"{booking['seat']:02d}")
    print("Fare       : ₹" + str(int(booking["fare"])))
    print("Status     :", booking["status"])

    print("=" * 45)


# ==========================================
# 7. SEARCH PASSENGER / BOOKING
# ==========================================

def search_booking():

    print("\n--- SEARCH PASSENGER / BOOKING ---")

    search = input(
        "Enter passenger name or booking ID: "
    ).lower()

    found = False

    print("\nSearch Results")
    print("-" * 45)

    for booking_id, booking in bookings.items():

        # Search by booking ID
        if search in booking_id.lower():

            print("Booking ID :", booking_id)
            print("Passenger  :", booking["name"])
            print("Journey    :", booking["journey"])
            print("Seat       :", f"{booking['seat']:02d}")
            print("Status     :", booking["status"])
            print("-" * 45)

            found = True

        # Search by passenger name
        elif search in booking["name"].lower():

            print("Booking ID :", booking_id)
            print("Passenger  :", booking["name"])
            print("Journey    :", booking["journey"])
            print("Seat       :", f"{booking['seat']:02d}")
            print("Status     :", booking["status"])
            print("-" * 45)

            found = True

    if found == False:
        print("No booking found.")


# ==========================================
# 8. MAIN MENU
# ==========================================

while True:

    print("\n")
    print("=" * 40)
    print("          BUS BOOKING SYSTEM")
    print("=" * 40)

    print("1. View Buses")
    print("2. View Available Seats")
    print("3. Book Ticket")
    print("4. Cancel Ticket")
    print("5. View Booking")
    print("6. Search Passenger / Booking")
    print("7. Exit")

    try:
        choice = int(input("\nEnter your choice: "))
    except ValueError:
        print("Please enter a number.")
        continue

    if choice == 1:
        view_buses()

    elif choice == 2:
        view_seats()

    elif choice == 3:
        book_ticket()

    elif choice == 4:
        cancel_ticket()

    elif choice == 5:
        view_booking()

    elif choice == 6:
        search_booking()

    elif choice == 7:
        print("\nThank you for using Bus Booking System!")
        break

    else:
        print("Invalid choice! Please try again.")
import math

# -------- LOCATION CLASS --------
class Location:
    def __init__(self, x, y):
        self.x = x
        self.y = y


# -------- USER CLASS --------
class User:
    def __init__(self, name, location):
        self.name = name
        self.location = location


# -------- DRIVER CLASS --------
class Driver:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.available = True
        self.earnings = 0


# -------- RIDE CLASS --------
class Ride:
    def __init__(self, user, driver, pickup, drop, fare):
        self.user = user
        self.driver = driver
        self.pickup = pickup
        self.drop = drop
        self.fare = fare
        self.status = "Completed"


# -------- DISTANCE + FARE --------
def calculate_distance(loc1, loc2):
    return math.sqrt((loc1.x - loc2.x)**2 + (loc1.y - loc2.y)**2)

def calculate_fare(distance):
    base_fare = 50
    per_km = 10
    return base_fare + (distance * per_km)


# -------- BOOKING SYSTEM --------
class BookingSystem:
    def __init__(self):
        self.drivers = []
        self.rides = []

    def add_driver(self, driver):
        self.drivers.append(driver)

    def find_nearest_driver(self, user_location):
        nearest = None
        min_dist = float('inf')

        for driver in self.drivers:
            if driver.available:
                dist = calculate_distance(user_location, driver.location)
                if dist < min_dist:
                    min_dist = dist
                    nearest = driver

        return nearest, min_dist

    def book_ride(self, user, drop_location):
        driver, _ = self.find_nearest_driver(user.location)

        if driver is None:
            print("No drivers available ❌")
            return

        trip_distance = calculate_distance(user.location, drop_location)
        fare = calculate_fare(trip_distance)

        ride = Ride(user, driver, user.location, drop_location, fare)
        self.rides.append(ride)

        driver.available = False
        driver.earnings += fare

        print(f"\n✅ Ride booked with driver {driver.name}")
        print(f"💰 Fare: ₹{fare:.2f}")

        # after ride complete driver becomes free again
        driver.available = True

    def show_all_rides(self):
        if not self.rides:
            print("No rides yet")
            return

        print("\n--- ALL RIDES ---")
        for ride in self.rides:
            print(f"User: {ride.user.name} | Driver: {ride.driver.name} | Fare: ₹{ride.fare:.2f}")

    def show_driver_earnings(self):
        print("\n--- DRIVER EARNINGS ---")
        for d in self.drivers:
            print(f"{d.name} earned ₹{d.earnings:.2f}")


# -------- MAIN PROGRAM --------
system = BookingSystem()

# Add drivers
system.add_driver(Driver("Rahul", Location(2, 3)))
system.add_driver(Driver("Amit", Location(10, 5)))
system.add_driver(Driver("Suresh", Location(6, 1)))

while True:
    print("\n===== UBER SYSTEM =====")
    print("1. Book Ride")
    print("2. Show Ride History")
    print("3. Show Driver Earnings")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter your name: ")
        px = float(input("Pickup X coordinate: "))
        py = float(input("Pickup Y coordinate: "))
        dx = float(input("Drop X coordinate: "))
        dy = float(input("Drop Y coordinate: "))

        user = User(name, Location(px, py))
        drop = Location(dx, dy)

        system.book_ride(user, drop)

    elif choice == "2":
        system.show_all_rides()

    elif choice == "3":
        system.show_driver_earnings()

    elif choice == "4":
        print("Thank you for using Uber clone 🚗")
        break

    else:
        print("Invalid choice")
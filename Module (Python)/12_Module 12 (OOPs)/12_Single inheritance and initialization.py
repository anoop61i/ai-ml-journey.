# Parent class with the common vehicle details
class vehicle:
    company = "XZY company"

    # Saves wheels, seats and top speed when a vehicle is created
    def __init__(self, n_wheels, n_seats, t_speed):
        print("vehicle init ")
        self.n_wheels = n_wheels
        self.n_seats = n_seats
        self.t_speed = t_speed

    # Returns a sentence describing the vehicle
    def get_detalis(self):
        return f"This vehicle has {self.n_wheels} wheels, {self.n_seats} seats, and top speed of {self.t_speed}k/hr"


# Child class, it inherits from vehicle
class car(vehicle):
    car_model = "XZY Model"

    # Saves the car's own values, then calls the parent's init with fixed values
    def __init__(self, car_type, drive_type):
        print("Car init")
        self.car_type = car_type
        self.drive_type = drive_type
        super().__init__(4, 5, 200) # we can aslo use vehicle.__init__ but then we have to pass self as 1st argu

    # Returns a sentence describing the car
    def car_detalis(self):
        return f"This car type is {self.car_type} and drive type is {self.drive_type}"


# Creates a car object and prints both descriptions
c1 = car("sports", "manual")
print(c1.car_detalis())
print(c1.get_detalis())
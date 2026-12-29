# Level 1, the top of the chain, holds the common vehicle details
class vehicle:
    company = "XZY company"

    # Saves wheels, seats and top speed
    def __init__(self, n_wheels, n_seats, t_speed):
        print("vehicle init ")
        self.n_wheels = n_wheels
        self.n_seats = n_seats
        self.t_speed = t_speed

    # Returns a sentence describing the vehicle
    def get_detalis(self):
            return f"This vehicle has {self.n_wheels} wheels, {self.n_seats} seats, and top speed of {self.t_speed}k/hr"
        

# Level 2, car inherits from vehicle, so it gets get_detalis for free
class car(vehicle):
    car_model = "XZY Model"

    # Saves the car's own values and hands the vehicle values up to level 1
    def __init__(self, car_type, drive_type, n_wheels, n_seats, t_speed):
        print("Car init")
        self.car_type = car_type
        self.drive_type = drive_type
        super().__init__(n_wheels, n_seats, t_speed)

    # Returns a sentence with the car type and drive type
    def car_detalis(self):
        return f"This car type is {self.car_type} and drive type is {self.drive_type}"


# Level 3, about_car inherits from car, and car already inherits from vehicle
# so the chain is vehicle -> car -> about_car
class about_car(car):
    print("init of about car")

    # Saves the car name and hands the rest up the chain to level 2
    def __init__(self, car_name, car_type, drive_type, n_wheels, n_seats, t_speed):
         self.car_name = car_name
         super().__init__(car_type, drive_type, n_wheels, n_seats, t_speed)

    # Returns a sentence with the car name
    def car_full_detalis(self):
         return f"the car {self.car_name} has the following feature"

# Creates a level 3 object, which can use methods from all three levels
c1 = about_car("bMW", "Sports", "Manual", 4,4,250)
print(c1.car_full_detalis())  # level 3 method
print(c1.get_detalis())       # level 1 method, inherited through car
print(c1.car_detalis())       # level 2 method
# Shows all the values saved in the object
print(c1.__dict__)
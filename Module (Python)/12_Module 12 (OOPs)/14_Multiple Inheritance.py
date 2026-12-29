# First parent class, holds the common vehicle details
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
        

# Second parent class, separate from vehicle, holds the car details
class car():
    car_model = "XZY Model"

    # Saves the car type and drive type
    def __init__(self, car_type, drive_type):
        print("Car init")
        self.car_type = car_type
        self.drive_type = drive_type

    # Returns a sentence with the car type and drive type
    def car_detalis(self):
        return f"This car type is {self.car_type} and drive type is {self.drive_type}"


# Multiple inheritance, the child gets everything from both vehicle and car
class about_car(vehicle, car):
    print("init of about car")

    # Saves the car name, then calls each parent's init one by one
    def __init__(self, car_name, car_type, drive_type, n_wheels, n_seats, t_speed):
         self.car_name = car_name
         # super() points to the first parent, vehicle
         super().__init__(n_wheels, n_seats, t_speed)
         # The second parent is called by its class name, so pass self ourselves
         car.__init__(self,car_type, drive_type)

    # Returns a sentence with the car name
    def car_full_detalis(self):
         return f"the car {self.car_name} has the following feature"

# Creates an object of the child class
c1 = about_car("bMW", "Sports", "Manual", 4,4,250)
# Uses its own method, then one method from each parent
print(c1.car_full_detalis())
print(c1.get_detalis())
print(c1.car_detalis())
# Shows all the values saved in the object
print(c1.__dict__)
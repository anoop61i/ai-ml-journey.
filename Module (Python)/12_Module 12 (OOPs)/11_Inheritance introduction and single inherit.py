# Parent class that holds the common vehicle details
class vehicle:

    # Runs when an object is created and saves the three values
    def __init__(self, n_wheels, n_seats, t_speed):
        self.n_wheels = n_wheels
        self.n_seats = n_seats
        self.t_speed = t_speed

    # Returns a sentence describing the vehicle
    def get_detalis(self):
        return f"This vehicle has {self.n_wheels} wheels, {self.n_seats} seats, and top speed of {self.t_speed}k/hr"

#v1 = vehicle(4,5,200)
#print(v1.get_detalis())

# Child class that gets everything from vehicle
class car(vehicle):
    pass

# Creates a car object
c1 = car(2,2,100)
print(c1.get_detalis())
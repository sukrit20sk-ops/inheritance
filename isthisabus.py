class vehical:
    def __init__(self, name,max_speed,mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class bus(vehical):
    pass

School_bus = bus("School Volvo", 180, 12)
print("Vehical Name:", School_bus.name, "Speed:", School_bus.max_speed, "Mileage:", School_bus.mileage)
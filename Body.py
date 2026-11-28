class Body:
    def __init__(self, mass, heat_capacity, temperature):
        if mass > 0:
            self.mass = mass
        else:
            print("Mass must be greater than 0")

        if heat_capacity > 0:
            self.heat_capacity = heat_capacity
        else:
            print("heat capacity must be greater than 0")

        if temperature >= 0:
            self.temperature = temperature
        else:
            print("Temperature must be 0 or above")
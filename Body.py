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

    def add_heat(self, heat):
        delta_t = heat / (self.mass * self.heat_capacity)
        self.temperature = self.temperature + delta_t
        return self.temperature




if __name__ == "__main__":
    body = Body(100, 0.15, 200)
    print(body.add_heat(20))
    print(body.add_heat(-40))

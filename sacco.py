class Sacco:
    def __init__(self, name, registration_number):
        self.name = name
        self.registration_number = registration_number
        self.vehicles = []

    def add_vehicle(self, vehicle):

        if vehicle.sacco is not None:   #checks whether the vehivle belongs to another sacco
            raise ValueError("The vehicle you have entered belongs to another SACCO")

        self.vehicles.append(vehicle)
        vehicle.sacco = self

    
    def remove_vehicle(self, vehicle):

        if vehicle not in self.vehicles:
            raise ValueError("The vehicle you want to remove is not found in this SACCO")
        
        self.vehicles.remove(vehicle)
        vehicle.sacco = None

    def display_details(self):
        print(f"SACCO: {self.name}")
        print(f"Registration/Plate Number: {self.registration_number}")
        print(f"Number of vehicles: {len(self.vehicles)}")

        for vehicle in self.vehicles:
            print(vehicle.registration)
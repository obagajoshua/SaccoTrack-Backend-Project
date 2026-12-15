class MaintenanceRecord:
    def __init__(self, vehicle, failure_type, date, cost, description):

        if cost < 0:
            raise ValueError("Maintenance cost cannot be negative")
        if not description.strip():
            raise ValueError("Description cannot be empty")
        
        self.vehicle = vehicle
        self.failure_type = failure_type
        self.date = date
        self.cost = cost
        self.description = description
        
                #connecting maintenance records to vehicle and failure types
        vehicle.maintenance_records.append(self)   
        failure_type.maintenance_records.append(self)

    @property
    def cost(self):
        return self.__cost
    
    @cost.setter
    def cost(self, new_cost):
        if not isinstance(new_cost, (int, float)) or isinstance(new_cost, bool):
            raise TypeError("Cost must be a number")
        

        if new_cost < 0:
            raise ValueError("Maintenance cost cannot be negative")

        self.__cost = new_cost

    def display_details(self):
        print(f"Vehicle: {self.vehicle.registration}")
        print(f"Failure: {self.failure_type.name}")
        print(f"Date: {self.date}")
        print(f"Cost: KES {self.cost}")
        print(f"Description: {self.description}")